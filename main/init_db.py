# main/init_db.py

import sqlite3
import pandas as pd
import os

# 현재 파일 위치
CURRENT_DIR = os.path.dirname(os.path.abspath(__file__))

# 프로젝트 루트(program) 경로
BASE_DIR = os.path.dirname(CURRENT_DIR)

# data 폴더 경로
DATA_DIR = os.path.join(BASE_DIR, "data")

# 파일 경로
EXCEL_PATH = os.path.join(DATA_DIR, "student.xlsx")
DB_PATH = os.path.join(DATA_DIR, "student.db")

# Excel 읽기
sheets = pd.read_excel(EXCEL_PATH, sheet_name=None)

# SQLite 연결
conn = sqlite3.connect(DB_PATH)

# 각 시트를 테이블로 저장
for sheet_name, df in sheets.items():
    df.to_sql(sheet_name, conn, if_exists="replace", index=False)
    print(f"{sheet_name} -> {len(df)}행 저장 완료")

conn.close()

print("student.db 생성 완료")