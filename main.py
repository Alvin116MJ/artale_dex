# main.py

from fastapi import FastAPI
from routers import api_monsters
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

# 若要讓前端可跨來源呼叫，需加入 CORS（先允許全部）
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # 實務上建議改成固定網址
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# 掛載路由
app.include_router(api_monsters.router)
#from routers import api_monsters_debug
#app.include_router(api_monsters_debug.router)

# 測試首頁用
@app.get("/")
def root():
    return {"msg": "Artale API is running"}
