import json
import uuid
from typing import Optional

from app.models.item import Item, ItemCreate, ItemUpdate
from app.services.redis_client import get_redis

ITEM_PREFIX = "item:"
ITEM_INDEX = "items:all"


def _item_key(item_id: str) -> str:
    return f"{ITEM_PREFIX}{item_id}"


def create_item(payload: ItemCreate) -> Item:
    r = get_redis()
    item_id = str(uuid.uuid4())
    item = Item(id=item_id, **payload.model_dump())
    r.set(_item_key(item_id), item.model_dump_json())
    r.sadd(ITEM_INDEX, item_id)
    return item


def get_item(item_id: str) -> Optional[Item]:
    r = get_redis()
    raw = r.get(_item_key(item_id))
    if raw is None:
        return None
    return Item(**json.loads(raw))


def list_items() -> list[Item]:
    r = get_redis()
    ids = r.smembers(ITEM_INDEX)
    items: list[Item] = []
    for item_id in ids:
        raw = r.get(_item_key(item_id))
        if raw:
            items.append(Item(**json.loads(raw)))
    return items


def update_item(item_id: str, payload: ItemUpdate) -> Optional[Item]:
    r = get_redis()
    raw = r.get(_item_key(item_id))
    if raw is None:
        return None
    existing = Item(**json.loads(raw))
    updated_data = existing.model_dump()
    for field, value in payload.model_dump(exclude_unset=True).items():
        updated_data[field] = value
    updated_item = Item(**updated_data)
    r.set(_item_key(item_id), updated_item.model_dump_json())
    return updated_item


def delete_item(item_id: str) -> bool:
    r = get_redis()
    deleted = r.delete(_item_key(item_id))
    r.srem(ITEM_INDEX, item_id)
    return deleted > 0
