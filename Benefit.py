import pandas as pd
#import oracledb
from datetime import datetime
import sqlite3
import time
from dateutil import parser

# STEP 0 : Date Format Handleing 
def parse_date(value):
    if pd.isna(value):
        return None
    try:
        return parser.parse(value)  
    except Exception:
        return None
    
    # Could not parse → return None or raise
    return None
 
# STEP 1: Reading    csv and process.
 
df = pd.read_csv("benefit.csv")
print("Loaded CSV:")
print(df.head())
df = df.replace(r'^\s*$', None, regex=True)
df = df.where(pd.notnull(df), None)
print(df)
#df["apply_date"] = df["apply_date"].apply(parse_date)
#df["apply_date"] = df["apply_date"].dt.strftime("%Y-%m-%d")
sourcecount = df.shape[0]

# STEP 2: My SQLLite dwh Connection
conn = sqlite3.connect("dim.db")
cursor = conn.cursor()
#dsn = cx_Oracle.makedsn("hostname", 1521, service_name="ORCLPDB1")

#cursor = conn.cursor()
print("Connected to SQLLite DWH")
# STEP 3: Insert Rows to DIM_JOB
insert_sql ="""INSERT INTO  BENEFICIARY (DESYNPUF_ID, BENE_BIRTH_DT, BENE_DEATH_DT, BENE_SEX_IDENT_CD, BENE_RACE_CD, BENE_ESRD_IND,	SP_STATE_CODE,	BENE_COUNTY_CD,	BENE_HI_CVRAGE_TOT_MONS, BENE_SMI_CVRAGE_TOT_MONS, BENE_HMO_CVRAGE_TOT_MONS, PLAN_CVRG_MOS_NUM,	SP_ALZHDMTA, SP_CHF, SP_CHRNKIDN, SP_CNCR, SP_COPD, SP_DEPRESSN, SP_DIABETES, SP_ISCHMCHT, SP_OSTEOPRS, SP_RA_OA, SP_STRKETIA, MEDREIMB_IP, BENRES_IP, PPPYMT_IP, MEDREIMB_OP, BENRES_OP, PPPYMT_OP, MEDREIMB_CAR, BENRES_CAR, PPPYMT_CAR) VALUES (:1, :2, :3, :4,:5, :6, :7, :8, :9, :10, :11, :12, :13, :14,:15, :16, :17, :18, :19, :20, :21, :22, :23, :24, :25, :26, :27, :28, :29, :30, :31, :32)"""
for _, row in df.iterrows():
    cursor.execute(insert_sql, (row["DESYNPUF_ID"], row["BENE_BIRTH_DT"], row["BENE_DEATH_DT"], row["BENE_SEX_IDENT_CD"], row["BENE_RACE_CD"], row["BENE_ESRD_IND"], row["SP_STATE_CODE"], row["BENE_COUNTY_CD"], row["BENE_HI_CVRAGE_TOT_MONS"], row["BENE_SMI_CVRAGE_TOT_MONS"], row["BENE_HMO_CVRAGE_TOT_MONS"], row["PLAN_CVRG_MOS_NUM"], row["SP_ALZHDMTA"], row["SP_CHF"], row["SP_CHRNKIDN"], row["SP_CNCR"], row["SP_COPD"], row["SP_DEPRESSN"], row["SP_DIABETES"], row["SP_ISCHMCHT"], row["SP_OSTEOPRS"], row["SP_RA_OA"], row["SP_STRKETIA"], row["MEDREIMB_IP"], row["BENRES_IP"], row["PPPYMT_IP"], row["MEDREIMB_OP"], row["BENRES_OP"], row["PPPYMT_OP"], row["MEDREIMB_CAR"], row["BENRES_CAR"], row["PPPYMT_CAR"]))

conn.commit()
print("Data inserted successfully!")
print("sleep begin now")
time.sleep(0.5)
cursor.execute("SELECT COUNT(*) FROM BENEFICIARY")
row = cursor.fetchone()
if row is None:
    count = 0
else:
    count = row[0]
print("Total record in the table", count)
#targetcount = cursor.fetchone()[0]
cursor.execute("insert into dwh_job_status (job_name,sourcecount,targetcount,status) values (?, ?, ?, ?)",("BENEFICIARY", sourcecount, count, "Completed"))
conn.commit()
print("jobs status table Updated with latest update.") 
# STEP 4: Cleanup Connection
cursor.close()
conn.close()
