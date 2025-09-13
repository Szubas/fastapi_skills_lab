from pydantic import BaseModel


class ItemBase(BaseModel):
    title: str
    description: str


class ItemDetails(ItemBase):
    category: str
    owner: str


class ItemCreate(ItemBase):
    category: str


class Item(ItemBase):
    id: int
    owner_id: int 
    category_id: int 
    image_id: int


class UserBase(BaseModel):
    email: str

class UserCreate(UserBase):
    password: str


class UserDetails(UserBase):
    role_id: int
    items: list[Item]

class UserItems(UserBase):
    items: list[ItemBase]


class UserActive(UserBase):
    is_active: bool


class User(UserBase):
    id: int
    is_active: bool
    role_id: int
    items: list[ItemBase]


class Token(BaseModel):
    access_token: str
    token_type: str


class TokenData(BaseModel):
    email: str 


class CategoryBase(BaseModel):
    name: str


class CategoryCreate(CategoryBase):
    description: str


class CategoryItems(CategoryBase):
    items: list[ItemBase]


class CategoryUpdate(CategoryBase):
    description: str


class Category(CategoryBase):
    id: int
    description: str
    items: list[Item] = []


class FileBase(BaseModel):
    id: int
    filename: str


class FileUser(FileBase):
    owner_id: int


class File(BaseModel):
    id: int
    name: str


class RoleBase(BaseModel):
    name: str


class Role(BaseModel):
    id: int
    name: str
