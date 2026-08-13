from fastapi import APIRouter, HTTPException, status

from app.models.item import Item, ItemCreate, ItemUpdate
from app.services import item_service

router = APIRouter(prefix="/items", tags=["items"])


@router.post("/", response_model=Item, status_code=status.HTTP_201_CREATED)
def create_item(payload: ItemCreate):
    return item_service.create_item(payload)


@router.get("/", response_model=list[Item])
def list_items():
    return item_service.list_items()


@router.get("/{item_id}", response_model=Item)
def get_item(item_id: str):
    item = item_service.get_item(item_id)
    if item is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Item not found")
    return item


@router.put("/{item_id}", response_model=Item)
def update_item(item_id: str, payload: ItemUpdate):
    item = item_service.update_item(item_id, payload)
    if item is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Item not found")
    return item


@router.delete("/{item_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_item(item_id: str):
    deleted = item_service.delete_item(item_id)
    if not deleted:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Item not found")
