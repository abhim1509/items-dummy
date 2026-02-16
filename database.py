from motor.motor_asyncio import AsyncIOMotorClient
from typing import AsyncGenerator
from fastapi import FastAPI

from app.config import settings

client: AsyncIOMotorClient = None


async def connect_to_mongo():
    global client
    client = AsyncIOMotorClient(settings.MONGO_URI)


async def close_mongo_connection():
    client.close()


def get_database():
    return client[settings.DB_NAME]
