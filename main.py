from fastapi import FastAPI
from contextlib import asynccontextmanager
from motor.motor_asyncio import AsyncIOMotorClient
import logging
from app.config import settings
from app.routes import router

@asynccontextmanager
async def lifespan(app: FastAPI):
    # Startup
    app.state.mongo_client = AsyncIOMotorClient(settings.MONGO_URI)
    app.state.database = app.state.mongo_client[settings.DB_NAME]
    logging.info("DB initialised.")
    yield  # App runs here

    # Shutdown
    app.state.mongo_client.close()
    logging.info("DB closed.")

app = FastAPI(lifespan=lifespan)
logging.info("Starting app.")
app.include_router(router)
