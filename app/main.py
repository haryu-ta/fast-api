from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware

from app.middleware.time import add_process_time_header
from app.routers.auth_router import router as auth_router
from app.routers.user_router import router as user_router
from app.routers.player_router import router as player_router

app = FastAPI()


# ミドルウェアを定義(カスタムミドルウェア)
@app.middleware("http")
async def add_time_middleware(request: Request, call_next):
    return await add_process_time_header(request, call_next)


app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
)


app.include_router(player_router)
app.include_router(user_router)
app.include_router(auth_router)


@app.get("/")
async def index():
    return {"message": "Hello, World!"}
