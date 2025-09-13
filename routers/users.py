from fastapi import APIRouter, Depends, HTTPException, Response
from sqlalchemy.orm import Session
from crud import users_crud
from db import schemas
from db.database import get_db


router = APIRouter(
    prefix="/users",
    tags=["users"]
    )

@router.post("", response_model=schemas.User, status_code=201)
def create_user(user: schemas.UserCreate,  db: Session = Depends(get_db)):
    db_user = users_crud.get_user_by_email(db, email=user.email)
    if db_user:
        raise HTTPException(status_code=400, detail="Email already registered")
    return users_crud.create_user(db=db, user=user)


@router.put("/{id}", response_model=schemas.UserItems)
def delete_user_items(user: schemas.User, db: Session = Depends(get_db)):
    db_user = users_crud.get_user_by_id(db, id=user.id)
    if db_user is None:
        raise HTTPException(status_code=404, detail="User not found")
    db_user.items = []



@router.get("", response_model=list[schemas.User])
def read_users(db: Session = Depends(get_db)):
    users = users_crud.get_users(db)
    return users


@router.get("/{id}", response_model=schemas.User)
def read_user(user_id: int, db: Session = Depends(get_db)):
    db_user = users_crud.get_user_by_id(db, id=user_id)
    if db_user is None:
        raise HTTPException(status_code=404, detail="User not found")
    return db_user


@router.delete("/{id}")
def delete_user(id: int, db: Session = Depends(get_db)):
    db_user = users_crud.get_user_by_id(id=id, db=db)
    if db_user is None:
        raise HTTPException(status_code=404, detail="User not found")
    users_crud.delete_user(db=db, id=id)
    return Response(status_code=204)
