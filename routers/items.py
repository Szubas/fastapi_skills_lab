from fastapi import APIRouter, Depends, HTTPException, Response, File, UploadFile, Form
from sqlalchemy.orm import Session
from typing import Annotated
from crud import items_crud as crud
from crud import users_crud, categories_crud, files_crud
from db import schemas, models
from db.database import get_db
import os


router = APIRouter(
    prefix="/items",
    tags=["items"]
)


@router.get("", response_model=list[schemas.Item])
def read_items(db: Session = Depends(get_db)):
    items = crud.get_items(db)
    return items

@router.get("/{id}", response_model=schemas.ItemDetails)
def read_item_by_id(id: int, db: Session = Depends(get_db)):
    db_item = crud.get_item_by_id(db=db, id=id)
    if db_item is None:
        raise HTTPException(status_code=404, detail="Item not found")
    return db_item

@router.put("/{id}", response_model=schemas.Item)
def update_item(id: int, item: schemas.ItemBase, db: Session = Depends(get_db)):
    db_item = crud.get_item_by_id(db=db, id=id)
    if db_item is None:
        raise HTTPException(status_code=404, detail="Item not found")
    return crud.update_item(db=db, item=item, id=id)

@router.get("/user/{id}", response_model=schemas.UserItems)
def read_user_items(
        email: str, db: Session = Depends(get_db)
    ):
    user = users_crud.get_user_by_email(db=db, email=email)
    if user is None:
        raise HTTPException(status_code=404, detail="User not found")
    user_items = crud.get_user_items(db=db, user_id=user.id)
    user_mail = user.email
    user = schemas.UserItems(items=user_items, email=user_mail)
    return user

@router.get("/category/{id}", response_model=schemas.CategoryItems)
def read_category_items(
        category_id: int, db: Session = Depends(get_db)
    ):
    category = categories_crud.get_category_by_id(category_id, db)
    if category is None:
        raise HTTPException(status_code=404, detail="Category not found")
    category_items = crud.get_category_items(db, category_id)
    category = schemas.CategoryItems(name=category.name, items=category_items)
    return category

@router.delete("/{id}")
def delete_item(id: int, db: Session = Depends(get_db)):
    db_item = crud.get_item_by_id(db=db, id=id)
    if db_item == None:
        raise HTTPException(status_code=404, detail="Item not found")
    crud.delete_item(db=db, db_item=db_item)
    return Response(status_code=204)

@router.post("", status_code=201, response_model=schemas.ItemCreate)
async def create_item(
        current_user: Annotated[models.User, Depends(users_crud.get_current_user)], 
        item: schemas.ItemCreate = Depends(), 
        file: UploadFile = File(...), 
        db: Session = Depends(get_db)
    ):
    file_extend = file.filename.split(".")[-1]
    if files_crud.check_file_extension(file.filename) is False:
        raise HTTPException(status_code=409, detail="Non acceptable file extension")
    uploaded_file_name = str(current_user.id) + "_" + str(item.title).replace(" ", "_") + "." + file_extend
    if os.path.isfile(f"./images/{uploaded_file_name}"):
        raise HTTPException(status_code=409, detail="Item already exist!")
    new_item = crud.create_item(item=item, db=db, owner=current_user, file_name=uploaded_file_name, category_name=item.category, file=file)
    if new_item is False:
        files_crud.delete_file(file_name=uploaded_file_name, db=db)
        raise HTTPException(status_code=403, detail="Category doesnt exist, needs admin permission")
    return new_item

