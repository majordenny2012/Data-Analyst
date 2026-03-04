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
 
df = pd.read_csv("out.csv")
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
insert_sql ="""INSERT INTO  OUTPATIENT (DESYNPUF_ID, CLM_ID, SEGMENT, CLM_FROM_DT, CLM_THRU_DT, PRVDR_NUM, CLM_PMT_AMT, NCH_PRMRY_PYR_CLM_PD_AMT, AT_PHYSN_NPI, OP_PHYSN_NPI, OT_PHYSN_NPI, NCH_BENE_BLOOD_DDCTBL_LBLTY_AM, ICD9_DGNS_CD_1, ICD9_DGNS_CD_2, ICD9_DGNS_CD_3, ICD9_DGNS_CD_4, ICD9_DGNS_CD_5, ICD9_DGNS_CD_6, ICD9_DGNS_CD_7, ICD9_DGNS_CD_8, ICD9_DGNS_CD_9, ICD9_DGNS_CD_10, ICD9_PRCDR_CD_1, ICD9_PRCDR_CD_2, ICD9_PRCDR_CD_3, ICD9_PRCDR_CD_4, ICD9_PRCDR_CD_5, ICD9_PRCDR_CD_6, NCH_BENE_PTB_DDCTBL_AMT, NCH_BENE_PTB_COINSRNC_AMT, ADMTNG_ICD9_DGNS_CD, HCPCS_CD_1, HCPCS_CD_2, HCPCS_CD_3, HCPCS_CD_4, HCPCS_CD_5, HCPCS_CD_6, HCPCS_CD_7, HCPCS_CD_8, HCPCS_CD_9, HCPCS_CD_10, HCPCS_CD_11, HCPCS_CD_12, HCPCS_CD_13, HCPCS_CD_14, HCPCS_CD_15, HCPCS_CD_16, HCPCS_CD_17, HCPCS_CD_18, HCPCS_CD_19, HCPCS_CD_20, HCPCS_CD_21, HCPCS_CD_22, HCPCS_CD_23, HCPCS_CD_24, HCPCS_CD_25, HCPCS_CD_26, HCPCS_CD_27, HCPCS_CD_28, HCPCS_CD_29, HCPCS_CD_30, HCPCS_CD_31, HCPCS_CD_32, HCPCS_CD_33, HCPCS_CD_34, HCPCS_CD_35, HCPCS_CD_36, HCPCS_CD_37, HCPCS_CD_38, HCPCS_CD_39, HCPCS_CD_40, HCPCS_CD_41, HCPCS_CD_42, HCPCS_CD_43, HCPCS_CD_44, HCPCS_CD_45) VALUES (:1, :2, :3, :4,:5, :6, :7, :8, :9, :10, :11, :12, :13, :14,:15, :16, :17, :18, :19, :20, :21, :22, :23, :24, :25, :26, :27, :28, :29, :30, :31, :32, :33, :34, :35, :36,:37, :38, :39, :40, :41, :42, :43, :44, :45, :46, :47, :48, :49, :50, :51, :52, :53, :54, :55, :56, :57, :58, :59, :60, :61, :62, :63, :64, :65, :66, :67, :68, :69, :70, :71, :72, :73, :74, :75, :76)"""
for _, row in df.iterrows():
    cursor.execute(insert_sql, (row["DESYNPUF_ID"], row["CLM_ID"], row["SEGMENT"], row["CLM_FROM_DT"], row["CLM_THRU_DT"], row["PRVDR_NUM"], row["CLM_PMT_AMT"], row["NCH_PRMRY_PYR_CLM_PD_AMT"], row["AT_PHYSN_NPI"], row["OP_PHYSN_NPI"], row["OT_PHYSN_NPI"], row["NCH_BENE_BLOOD_DDCTBL_LBLTY_AM"], row["ICD9_DGNS_CD_1"], row["ICD9_DGNS_CD_2"], row["ICD9_DGNS_CD_3"], row["ICD9_DGNS_CD_4"], row["ICD9_DGNS_CD_5"], row["ICD9_DGNS_CD_6"], row["ICD9_DGNS_CD_7"], row["ICD9_DGNS_CD_8"], row["ICD9_DGNS_CD_9"], row["ICD9_DGNS_CD_10"], row["ICD9_PRCDR_CD_1"], row["ICD9_PRCDR_CD_2"], row["ICD9_PRCDR_CD_3"], row["ICD9_PRCDR_CD_4"], row["ICD9_PRCDR_CD_5"], row["ICD9_PRCDR_CD_6"], row["NCH_BENE_PTB_DDCTBL_AMT"], row["NCH_BENE_PTB_COINSRNC_AMT"], row["ADMTNG_ICD9_DGNS_CD"], row["HCPCS_CD_1"], row["HCPCS_CD_2"], row["HCPCS_CD_3"], row["HCPCS_CD_4"], row["HCPCS_CD_5"], row["HCPCS_CD_6"], row["HCPCS_CD_7"], row["HCPCS_CD_8"], row["HCPCS_CD_9"], row["HCPCS_CD_10"], row["HCPCS_CD_11"], row["HCPCS_CD_12"], row["HCPCS_CD_13"], row["HCPCS_CD_14"], row["HCPCS_CD_15"], row["HCPCS_CD_16"], row["HCPCS_CD_17"], row["HCPCS_CD_18"], row["HCPCS_CD_19"], row["HCPCS_CD_20"], row["HCPCS_CD_21"], row["HCPCS_CD_22"], row["HCPCS_CD_23"], row["HCPCS_CD_24"], row["HCPCS_CD_25"], row["HCPCS_CD_26"], row["HCPCS_CD_27"], row["HCPCS_CD_28"], row["HCPCS_CD_29"], row["HCPCS_CD_30"], row["HCPCS_CD_31"], row["HCPCS_CD_32"], row["HCPCS_CD_33"], row["HCPCS_CD_34"], row["HCPCS_CD_35"], row["HCPCS_CD_36"], row["HCPCS_CD_37"], row["HCPCS_CD_38"], row["HCPCS_CD_39"], row["HCPCS_CD_40"], row["HCPCS_CD_41"], row["HCPCS_CD_42"], row["HCPCS_CD_43"], row["HCPCS_CD_44"], row["HCPCS_CD_45"]))

conn.commit()
print("Data inserted successfully!")
print("sleep begin now")
time.sleep(0.5)
cursor.execute("SELECT COUNT(*) FROM OUTPATIENT")
row = cursor.fetchone()
if row is None:
    count = 0
else:
    count = row[0]
print("Total record in the table", count)
#targetcount = cursor.fetchone()[0]
cursor.execute("insert into dwh_job_status (job_name,sourcecount,targetcount,status) values (?, ?, ?, ?)",("OUTPATIENT", sourcecount, count, "Completed"))
conn.commit()
print("jobs status table Updated with latest update.") 
# STEP 4: Cleanup Connection
cursor.close()
conn.close()
