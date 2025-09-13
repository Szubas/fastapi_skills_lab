from sqlalchemy.orm import Session
from db import models, schemas
from fastapi import HTTPException, Depends
from jose import jwt, JWTError
from auth import auth
from typing import Annotated
from db.database import get_db
import random


class UsersCrud():
    def generate_id():
        id = random.randint(10000, 100000)
        return id


    def get_user_by_id(self, db: Session, id: int):
        db_user = db.query(models.User).filter(models.User.id == id).first()
        user = schemas.UserDetails(email=db_user.email, role=db_user.role_id, items=db_user.items)
        return user

    def get_user_by_email(self, db: Session, email: str):
        return db.query(models.User).filter(models.User.email == email).first()


    def get_users(self, db: Session):
        return db.query(models.User).all()
    

    def create_user(self, db: Session, user: schemas.UserCreate):
        id = UsersCrud.generate_id()
        items = []
        password = auth.get_password_hash(user.password)
        db_user = models.User(id=id, email=user.email, items = items, password=password)
        db.add(db_user)
        db.commit()
        db.refresh(db_user)
        return db_user
    

    def delete_user(self, db: Session, id: int):
        db.query(models.User).where(models.User.id == id).delete()
        db.query(models.Item).where(models.Item.owner_id == id).delete()
        db.commit()
        db.refresh
        return True

    
    def authenticate_user(self, db: Session, email: str, password: str):
        user = UsersCrud().get_user_by_email(db=db, email=email)
        if user is None:
            raise HTTPException(status_code=404, detail="User not found")
        if not auth.verify_password(password, user.password):
            return False
        return user


    async def get_current_user(self, token: Annotated[str, Depends(auth.oauth2_scheme)], db=Depends(get_db)):
        credentials_exception = HTTPException(
            status_code=401,
            detail="Could not validate credentials",
            headers={"WWW-Authenticate": "Bearer"},
        )
        try:
            payload = jwt.decode(token, auth.SECRET_KEY, algorithms=[auth.ALGORITHM])
            email: str = payload.get("sub")
            if email is None:
                raise credentials_exception
            token_data = schemas.TokenData(email=email)
        except JWTError:
            raise credentials_exception
        user = UsersCrud().get_user_by_email(email=token_data.email, db = db)
        if user is None:
            raise credentials_exception
        return user

    async def get_current_active_user(
        self, current_user: Annotated[schemas.User, Depends(get_current_user)]
    ):
        if current_user.is_active is False:
            raise HTTPException(status_code=400, detail="Inactive user")
        return current_user

    

users_crud = UsersCrud()
