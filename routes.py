from fastapi import APIRouter, Depends, HTTPException
from motor.motor_asyncio import AsyncIOMotorCollection
from bson import ObjectId
from app.schemas import ItemCreate, ItemResponse
from app.deps import get_item_collection
import logging

router = APIRouter()


# CREATE
@router.post("/items", response_model=ItemResponse)
async def create_item(
    item: ItemCreate,
    collection: AsyncIOMotorCollection = Depends(get_item_collection)
):
    logging.info("Inside post route")
    result = await collection.insert_one(item.dict())
    logging.info("Inside post route")
    created = await collection.find_one({"_id": result.inserted_id})

    return {
        "id": str(created["_id"]),
        "name": created["name"],
        "description": created.get("description"),
        "price": created["price"],
    }


# READ ALL
@router.get("/items")
async def get_items(
    collection: AsyncIOMotorCollection = Depends(get_item_collection)
):
    items = []
    async for item in collection.find():
        items.append({
            "id": str(item["_id"]),
            "name": item["name"],
            "description": item.get("description"),
            "price": item["price"],
        })
    return items


# READ ONE
@router.get("/items/{item_id}", response_model=ItemResponse)
async def get_item(
    item_id: str,
    collection: AsyncIOMotorCollection = Depends(get_item_collection)
):
    if not ObjectId.is_valid(item_id):
        raise HTTPException(status_code=400, detail="Invalid ID")

    item = await collection.find_one({"_id": ObjectId(item_id)})

    if not item:
        raise HTTPException(status_code=404, detail="Item not found")

    return {
        "id": str(item["_id"]),
        "name": item["name"],
        "description": item.get("description"),
        "price": item["price"],
    }


# UPDATE
@router.put("/items/{item_id}")
async def update_item(
    item_id: str,
    item: ItemCreate,
    collection: AsyncIOMotorCollection = Depends(get_item_collection)
):
    if not ObjectId.is_valid(item_id):
        raise HTTPException(status_code=400, detail="Invalid ID")

    result = await collection.update_one(
        {"_id": ObjectId(item_id)},
        {"$set": item.dict()}
    )

    if result.matched_count == 0:
        raise HTTPException(status_code=404, detail="Item not found")

    return {"message": "Updated successfully"}


# DELETE
@router.delete("/items/{item_id}")
async def delete_item(
    item_id: str,
    collection: AsyncIOMotorCollection = Depends(get_item_collection)
):
    if not ObjectId.is_valid(item_id):
        raise HTTPException(status_code=400, detail="Invalid ID")

    result = await collection.delete_one({"_id": ObjectId(item_id)})

    if result.deleted_count == 0:
        raise HTTPException(status_code=404, detail="Item not found")

    return {"message": "Deleted successfully"}
