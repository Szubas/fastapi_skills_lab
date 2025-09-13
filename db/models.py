from sqlalchemy import ForeignKey, String, UniqueConstraint
from sqlalchemy.orm import relationship, Mapped, mapped_column
from typing import List
from .database import Base


class User(Base):
    __tablename__ = "users"

    id: Mapped[int] = mapped_column(primary_key=True)
    email: Mapped[int] = mapped_column(String(50), unique=True) 
    password: Mapped[str] = mapped_column(String(100))
    role_id: Mapped[int] = mapped_column(ForeignKey('roles.id'), nullable=True)
    is_active: Mapped[bool] = mapped_column(default=True)

    role: Mapped['Role'] = relationship(back_populates="users")
    items: Mapped[List['Item']] = relationship(back_populates="owner")
    files: Mapped[List['File']] = relationship(back_populates="owner")


class Category(Base):
    __tablename__ = "categories"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(20), unique=True)
    description: Mapped[str] = mapped_column(String(255))

    items: Mapped[List['Item']] = relationship(back_populates="category")


class Item(Base):
    __tablename__ = "items"

    id: Mapped[int] = mapped_column(primary_key=True)
    title: Mapped[str] = mapped_column(String(50))
    description: Mapped[str] = mapped_column(String(255))
    image_id: Mapped[int] = mapped_column(ForeignKey('files.id'), nullable=True)
    owner_id: Mapped[int] = mapped_column(ForeignKey('users.id'), nullable=False)
    category_id: Mapped[int] = mapped_column(ForeignKey('categories.id'), nullable=False)

    image: Mapped["File"] = relationship(back_populates="item")
    owner: Mapped["User"] = relationship(back_populates="items")
    category: Mapped["Category"] = relationship(back_populates="items")

    __table_args__ = (UniqueConstraint("image_id"),)

class File(Base):
    __tablename__ = "files"

    id: Mapped[int] = mapped_column(primary_key=True)
    filename: Mapped[str] = mapped_column(String(50), nullable=False)
    owner_id: Mapped[int] = mapped_column(ForeignKey('users.id'), nullable=False)
    
    owner: Mapped["User"] = relationship(back_populates="files")
    item: Mapped["Item"] = relationship(back_populates="image")


class Role(Base):
    __tablename__ = "roles"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(20), unique=True, nullable=False)

    users: Mapped[List['User']] = relationship(back_populates="role")
