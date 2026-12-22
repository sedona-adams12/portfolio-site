from fastapi import APIRouter, Form, Request

from app import database
from app.config import templates

router = APIRouter()


@router.get("/")
def home(request: Request):
    return templates.TemplateResponse(request, "home.html")


@router.get("/about")
def about(request: Request):
    return templates.TemplateResponse(request, "about.html")


@router.get("/contact")
def contact(request: Request):
    return templates.TemplateResponse(request, "contact.html")


@router.post("/contact")
def send(request: Request,
         email: str = Form(max_length=200),
         body: str = Form(max_length=2000)):
    database.query("INSERT INTO messages (email, body) VALUES (?, ?)", (email, body))
    return templates.TemplateResponse(request, "contact.html", {"sent": True})


@router.get("/projects")
def projects(request: Request):
    return templates.TemplateResponse(request, "projects.html")
