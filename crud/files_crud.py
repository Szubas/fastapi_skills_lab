from sqlalchemy.orm import Session
from fastapi import UploadFile
from db import models
import random, shutil, os

def generate_id():
        id = random.randint(10000, 100000)
        return id

FILE_EXT = ['.png', '.img', '.jpg', '.jpeg']

class FilesCrud:
    def create_file(self, owner_id: int, file_name: str, file: UploadFile, db: Session):
        id = generate_id()
        db_file = models.File(id=id, filename=file_name, owner_id=owner_id)
        with open(f"./images/{file_name}", "wb") as buffer:
            shutil.copyfileobj(file.file, buffer)
        db.add(db_file)
        db.commit()
        db.refresh
        return db_file
    
    def delete_file(self, file_name: str, db: Session):
        db.query(models.File).where(models.File.filename == file_name).delete()
        db.commit()
        db.refresh

    def find_file_by_name(self, file_name: str):
        file_name = file_name.replace(" ", "_")
        for f in FILE_EXT:
            file = file_name + f
            if os.path.isfile(f"./images/{file}"):
                return file
            file = ""
        return False
    
    def get_files_by_owner(self, owner_id: int, db: Session):
        owner = str(owner_id)
        db_files = db.query(models.File).where(models.File.owner_id == owner_id).all()
        files = []
        if db_files is None:
            return files        
        for f in os.listdir("./images"):
            if f.find(owner) != -1:
                files.append(f)
        return files

    def get_files_list(self, db: Session):
        return db.query(models.File).all()
        

    def check_file_extension(self, filename: str):
        if filename.endswith(('.png', '.img', '.jpg', 'jpeg')) is False:
            return False
        return True


files_crud = FilesCrud()

