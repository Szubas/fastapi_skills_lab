from sqlalchemy.orm import Session
import random
from db import models, schemas


class CategoriesCrud():
    def generate_id():
        id = random.randint(10000, 100000)
        return id

    def get_categories(self, db: Session):
        return db.query(models.Category).all()
    
    def get_category_by_id(self, id:int, db: Session):
        db_category = db.query(models.Category).where(models.Category.id == id).first()
        return db_category
    
    def get_category_by_name(self, name: str, db: Session):
        db_category = db.query(models.Category).where(models.Category.name == name).first()
        return db_category

    def get_category_items(self, db: Session, category_id: int):
        return db.query(models.Item).where(models.Item.category_id == category_id).all()

    def update_category(self, db: Session, category_id: int, category: schemas.CategoryUpdate):
        db_category = db.query(models.Category).where(models.Category.id == category_id).first()
        db_category.name = category.name
        db_category.description = category.description
        db.commit()
        db.refresh
        return db_category

    def create_category(self, db: Session, category: schemas.CategoryCreate):
        id = CategoriesCrud.generate_id()
        db_category = models.Category(id=id, name=category.name, description=category.description)
        db.add(db_category)
        db.commit()
        db.refresh(db_category)
        return db_category
    
    def delete_category(self, db: Session, id: int):
        db.query(models.Category).where(models.Category.id == id).delete()
        db.query(models.Item).where(models.Item.category_id == id).delete()
        db.commit()
        db.refresh



categories_crud = CategoriesCrud()
