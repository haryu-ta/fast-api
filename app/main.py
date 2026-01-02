from fastapi import FastAPI

from app.routers.auth_router import router as auth_router
from app.routers.user_router import router as user_router
from app.routers.player_router import router as player_router

app = FastAPI()

app.include_router(player_router)
app.include_router(user_router)
app.include_router(auth_router)


@app.get("/")
async def index():
    return {"message": "Hello, World!"}
