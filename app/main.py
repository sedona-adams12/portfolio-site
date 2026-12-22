from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles

from app import database
from app.config import BASE
from app.routes import gallery, pages

database.setup()
app = FastAPI()
app.mount("/static", StaticFiles(directory=BASE / "static"), name="static")
app.include_router(pages.router)
app.include_router(gallery.router)
