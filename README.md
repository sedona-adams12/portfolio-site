# Portfolio and release gallery

A multi-page FastAPI site that turns GitHub releases into artwork.

![Home page of my portfolio](docs/screenshot.png)

## Features

- Pages for my projects, background, resume and contact links
- A gallery that generates artwork from a GitHub project's latest release
- A JSON endpoint at `/api/releases`

## Built with

Python, FastAPI, Jinja, SQLite, HTML, CSS and JavaScript.

## Run

    pip install -r requirements.txt
    uvicorn app.main:app --reload

Then open http://127.0.0.1:8000.

## Test

    python -m pytest