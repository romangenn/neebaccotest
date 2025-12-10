from sqlalchemy.orm import Session
from typing import List, Optional
from app.models.item import Item
from app.schemas.item import Item_create,Item_response,Item_update_client,Item_update_manager,ItemResponseWithHS


class ItemCRUD:

    def create(self, db: Session, item_data: Item_create) -> Item:
        db_item = Item(**item_data.model_dump())
        db.add(db_item)
        db.commit()
        db.refresh(db_item)
        return db_item
    