import os
import oracledb
from dotenv import load_dotenv

load_dotenv()

oracledb.init_oracle_client(
    lib_dir=r"C:\oracle\instantclient_21_17"
)

dsn = oracledb.makedsn(
    os.getenv("DB_HOST"),
    int(os.getenv("DB_PORT")),
    service_name=os.getenv("DB_SERVICE")
)

connection = oracledb.connect(
    user=os.getenv("DB_USER"),
    password=os.getenv("DB_PASSWORD"),
    dsn=dsn
)

cursor = connection.cursor()