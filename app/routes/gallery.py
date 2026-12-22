from fastapi import APIRouter, Form, HTTPException, Request
from fastapi.responses import RedirectResponse

from app import database
from app.art import make_svg
from app.config import templates
from app.github import latest_release

router = APIRouter()


def all_releases():
    return database.query("SELECT * FROM releases ORDER BY id DESC")


def show(request, error=None):
    works = [(r, make_svg(r["repo"] + r["version"])) for r in all_releases()]
    return templates.TemplateResponse(
        request, "gallery.html", {"works": works, "error": error})


@router.get("/gallery")
def gallery(request: Request):
    return show(request)


@router.post("/gallery")
def add(request: Request, repo: str = Form(max_length=100)):
    repo = repo.strip().lower()
    try:
        version, date = latest_release(repo)
    except ValueError as error:
        return show(request, str(error))
    database.query(
        "INSERT OR IGNORE INTO releases (repo, version, date) VALUES (?, ?, ?)",
        (repo, version, date))
    return RedirectResponse("/gallery", status_code=303)


@router.get("/gallery/{release_id}")
def piece(request: Request, release_id: int):
    rows = database.query("SELECT * FROM releases WHERE id = ?", (release_id,))
    if not rows:
        raise HTTPException(404, "Artwork not found")
    art = make_svg(rows[0]["repo"] + rows[0]["version"])
    return templates.TemplateResponse(
        request, "piece.html", {"r": rows[0], "art": art})


@router.get("/api/releases")
def api():
    return [dict(row) for row in all_releases()]
