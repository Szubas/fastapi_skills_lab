from fastapi import UploadFile
from sqlalchemy.orm import Session
from db import models, schemas
from crud.files_crud import files_crud
import random


class ItemsCrud:
    def generate_id():
        id = random.randint(10000, 100000)
        return id

    def create_item(self, db: Session, owner: models.User, item: schemas.ItemCreate, file_name: str, category_name: str, file: UploadFile):
        from crud import categories_crud
        db_category = db.query(models.Category).where(models.Category.name == category_name).first()
        if db_category is None:
            if owner.role_id == 2:
                category = schemas.CategoryCreate(name=category_name, description=f"new category automatic created with new item by {owner.email}")
                categories_crud.create_category(db=db, category=category)
                db_category = db.query(models.Category).where(models.Category.name == category_name).first().id
            else: return False
        files_crud.create_file(owner_id=owner.id, file_name=file_name, file=file, db=db)
        image_id = db.query(models.File).where(models.File.filename == file_name).first().id
        category_id = db_category.id
        id = ItemsCrud.generate_id()
        db_item = models.Item(id=id, title=item.title, description=item.description, owner_id=owner.id, category_id=category_id, image_id=image_id)
        db.add(db_item)
        db.commit()
        db.refresh
        return db_item


    def get_items(self, db: Session):
        return db.query(models.Item).all()


    def get_item_by_id(self, db: Session, id: int):
        db_item = db.query(models.Item).filter(models.Item.id == id).first()
        item_category = db.query(models.Category).where(models.Category.id == db_item.category_id).first().name
        item_owner = db.query(models.User).where(models.User.id == db_item.owner_id).first().email
        item_details = schemas.ItemDetails(category=item_category, owner=item_owner, title=db_item.title, description=db_item.description)
        return item_details


    def get_user_items(self, db: Session, user_id: int):
        user_items = db.query(models.Item).where(models.Item.owner_id == user_id).all()
        items = []
        for u in user_items:
            items.append({"title": u.title, "description": u.description})
        return items
    

    def get_category_items(self, db: Session, category_id: int):
        category_items = db.query(models.Item).where(models.Item.category_id == category_id).all()
        items = []
        for u in category_items:
            items.append({"title": u.title, "description": u.description})
        return items
    

    def update_item(self, db: Session, item: models.Item, id: int):
        db_item = db.query(models.Item).where(models.Item.id == id).first()
        db_item.title = item.title
        db_item.description = item.description
        db.commit()
        db.refresh
        return db_item


    def delete_item(self, db: Session, db_item: models.Item):
        from crud import files_crud
        file_name = db.query(models.File).where(models.File.id == db_item.image_id).first().filename
        files_crud.delete_file(file_name=file_name, db=db)
        db.query(models.Item).filter(models.Item.id == db_item.id).delete()
        db.commit()
        db.refresh    



items_crud = ItemsCrud()
