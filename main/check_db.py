# main/check_db.py

import sqlite3
import pandas as pd
import os

# 현재 파일 위치
CURRENT_DIR = os.path.dirname(os.path.abspath(__file__))

# 프로젝트 루트(program) 경로
BASE_DIR = os.path.dirname(CURRENT_DIR)

# DB 경로
DB_PATH = os.path.join(BASE_DIR, "data", "student.db")

# SQLite 연결
conn = sqlite3.connect(DB_PATH)

# 데이터 조회
df = pd.read_sql("SELECT * FROM student", conn)

print(df.head())

conn.close()