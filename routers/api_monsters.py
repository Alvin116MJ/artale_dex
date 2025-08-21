from fastapi import APIRouter, Query
from pydantic import BaseModel
from typing import List
import mysql.connector
import urllib.parse

router = APIRouter()

IMG_BASE_PATH = "http://localhost:5173/images"

def get_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="12345678",
        database="artale_db",
        charset="utf8mb4"
    )

class MonsterItem(BaseModel):
    id: int
    name: str
    level: int
    hp: int
    mp: int
    exp: int
    avoid: int
    def_: int  # def 是保留字
    mdef: int
    hitrate: int
    map_names: List[str]
    items: List[str]
    img_file: str

@router.get("/api/monsters", response_model=List[MonsterItem])
def search_monsters(name: str = Query("")):
    conn = None
    cursor = None
    try:
        conn = get_connection()
        cursor = conn.cursor()

        sql = f"""
            SELECT 
                m.id,
                m.name,
                m.level,
                m.hp,
                m.mp,
                m.exp,
                m.avoid,
                m.def,
                m.mdef,
                m.hitrate,
                m.img_file
            FROM monsters m
            WHERE m.name LIKE '%{name}%'
        """
        cursor.execute(sql)
        rows = cursor.fetchall()

        result = []
        for row in rows:
            (
                monster_id, monster_name, level, hp, mp, exp, avoid,
                def_val, mdef, hitrate, img_file
            ) = row

            img_url = f"{IMG_BASE_PATH}/{img_file}" if img_file else ""

            # 查地圖名稱（多對多）
            cursor.execute("""
                SELECT mp.name
                FROM monster_maps mm
                JOIN maps mp ON mm.map_id = mp.id
                WHERE mm.monster_id = %s
            """, (monster_id,))
            map_names = [row[0] for row in cursor.fetchall()]

            # 查掉落物名稱（多對多）
            cursor.execute("""
                SELECT i.name
                FROM monster_items mi
                JOIN items i ON mi.item_id = i.id
                WHERE mi.monster_id = %s
            """, (monster_id,))
            items = [row[0] for row in cursor.fetchall()]

            result.append(MonsterItem(
                id=monster_id,
                name=monster_name,
                level=level,
                hp=hp,
                mp=mp,
                exp=exp,
                avoid=avoid,
                def_=def_val,
                mdef=mdef,
                hitrate=hitrate,
                map_names=map_names,
                items=items,
                img_file=img_url
            ))

        return result

    except Exception as e:
        print(f"❌ 查詢錯誤：{e}")
        return []

    finally:
        if cursor: cursor.close()
        if conn: conn.close()
