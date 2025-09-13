from fastapi import FastAPI
from routers import users, items, categories, token, files

app = FastAPI()

app.include_router(users.router)
app.include_router(items.router)
app.include_router(categories.router)
app.include_router(token.router)
app.include_router(files.router)
