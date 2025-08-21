from fastapi import APIRouter, Query
from typing import List
import mysql.connector

router = APIRouter()

# 資料庫連線
def get_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="你的密碼",   # ← 請換成你自己的密碼
        database="artale_db",
        charset="utf8mb4"       # ✅ 中文查詢強烈建議加上
    )

# 測試用 API：只查名字，回傳 List[str]
@router.get("/api/monsters", response_model=List[str])
def search_monsters(name: str = Query("")):
    conn = None
    cursor = None
    try:
        conn = get_connection()
        cursor = conn.cursor()

        # 使用 f-string 組出完整 SQL
        sql = f"SELECT name FROM monsters WHERE name LIKE '%{name}%'"
        print(f"🔍 執行 SQL：{sql}")

        cursor.execute(sql)
        rows = cursor.fetchall()
        print(f"✅ 查詢結果 rows：{rows}")

        return [row[0] for row in rows]

    except Exception as e:
        print(f"❌ 查詢錯誤：{e}")
        return []

    finally:
        if cursor: cursor.close()
        if conn: conn.close()
