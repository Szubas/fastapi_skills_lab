from fastapi import APIRouter, File, UploadFile, HTTPException, status, Depends, Response
from starlette.responses import FileResponse
from typing import Annotated
from crud import users_crud, files_crud as crud
from db import models, schemas
from db.database import get_db
from sqlalchemy.orm import Session
import os

router = APIRouter(
    prefix="/files",
    tags=["files"]
)


@router.post("", status_code=201)
async def upload_file(filename: str, current_user: Annotated[models.User, Depends(users_crud.get_current_user)], file: UploadFile = File(...), db: Session = Depends(get_db)):
    file_extend = file.filename.split(".")[-1]
    if crud.check_file_extension(filename=file.filename) is False:
        raise HTTPException(status_code=409, detail="Non acceptable file extension")
    uploaded_file_name = str(current_user.id) + "_" + filename.replace(" ", "_") + "." + file_extend
    file_checker = f"./images/{uploaded_file_name}"
    if os.path.isfile(file_checker):
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="File already exist!")
    return crud.create_file(owner_id=current_user.id ,file_name=uploaded_file_name, file=file, db=db)


@router.get("/{file_name}")
async def get_file(file_name: str, current_user: Annotated[models.User, Depends(users_crud.get_current_user)]):
    file = f"{current_user.id}_{file_name}"
    api_file = crud.find_file_by_name(file_name=file)
    if api_file is False:
        raise HTTPException(status_code=404, detail=f"File not found")
    return FileResponse(f"./images/{api_file}")


@router.get("", response_model=list[schemas.FileBase])
def get_files(db: Session = Depends(get_db)):
    return crud.get_files_list(db=db)


@router.get("/")
def get_current_user_files(current_user: Annotated[models.User, Depends(users_crud.get_current_user)], db: Session = Depends(get_db)):
    return crud.get_files_by_owner(owner_id=current_user.id, db=db)


@router.delete("/{file_name}")
async def remove_file(file_name: str, current_user: Annotated[models.User, Depends(users_crud.get_current_user)], db: Session = Depends(get_db)):
    file_name = f"{current_user.id}_{file_name}"
    api_file = crud.find_file_by_name(file_name=file_name)
    if os.path.isfile(f"./images/{api_file}"):
        crud.delete_file(file_name=api_file, db=db)
        os.remove(f"./images/{api_file}")
        return Response(status_code=204)
    raise HTTPException(status_code=404, detail=f"File not found!")


