from fastapi import FastAPI
from app.core.logging import setup_logging
from app.routers.endpoints.users import router as users_router
from app.routers.endpoints.auth import router as auth_router
from app.routers.endpoints.token import router as token_router
from app.routers.endpoints.event import router as event_router

import logging

setup_logging()
logging.getLogger("TEST").info("✅ LOGGING WORKS")
logging.getLogger("TEST").warning("⚠️ WARNING WORKS")
app = FastAPI()

app.include_router(users_router)
app.include_router(auth_router)
app.include_router(token_router)
app.include_router(event_router)
