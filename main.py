from fastapi import FastAPI

from app.routers.endpoints.users import router as users_router
from app.routers.endpoints.auth import router as auth_router


app = FastAPI()

app.include_router(users_router)
app.include_router(auth_router)
