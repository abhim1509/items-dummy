from fastapi import Request, Depends
from motor.motor_asyncio import AsyncIOMotorCollection

async def get_item_collection(
    request: Request
) -> AsyncIOMotorCollection:
    return request.app.state.database["items"]
