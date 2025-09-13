from fastapi import APIRouter, Depends, HTTPException, Response
from sqlalchemy.orm import Session
from crud import categories_crud as crud
from db import schemas, models
from db.database import get_db

router = APIRouter(
    prefix="/categories",
    tags=["categories"]
)


@router.get("", response_model=list[schemas.Category])
def read_categories(db: Session = Depends(get_db)):
    categories = crud.get_categories(db=db)
    return categories

@router.post("", response_model=schemas.CategoryCreate, status_code=201)
def create_category(category: schemas.CategoryCreate, db: Session = Depends(get_db)):
    return crud.create_category(db=db, category=category)

@router.get("/{id}", response_model=schemas.Category)
def read_category(id: str, db: Session = Depends(get_db)):
    db_category = crud.get_category_by_id(id=id, db=db)
    if db_category is None:
        raise HTTPException(status_code=404, detail="Category not found")
    return db_category

@router.put("/{id}")
def update_category(id: str, category: schemas.CategoryUpdate, db: Session = Depends(get_db)):
    db_category = crud.get_category_by_id(id=id, db=db)
    if db_category is None:
        raise HTTPException(status_code=404, detail="Category not found")
    crud.update_category(db=db, category_id=id, category=category)
    return db_category

@router.delete("/{id}")
def delete_category(id: int, db: Session = Depends(get_db)):
    db_category = crud.get_category_by_id(db=db, id=id)
    if db_category == None:
        raise HTTPException(status_code=404, detail="Item not found")
    crud.delete_category(db=db, id=id)
    return Response(status_code=204)
