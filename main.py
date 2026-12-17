from fastapi import FastAPI

from app.routers.endpoints.users import router as users_router

app = FastAPI()

app.include_router(users_router)
