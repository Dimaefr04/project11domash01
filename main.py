from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
from pydantic import BaseModel

app = FastAPI(title="Клуб будущего")
templates = Jinja2Templates(directory="templates")

events = [
    {
        "id": 1,
        "title": "Создание игр",
        "direction": "Инженерия",
        "seats": 5,
        "status": "Открыта"
    },
    {
        "id": 2,
        "title": "Космический квест",
        "direction": "Космонавтика",
        "seats": 0,
        "status": "Завершена"
    },
    {
        "id": 3,
        "title": "Лаборатория марсоходов",
        "direction": "Инженерия",
        "seats": 8,
        "status": "Открыта"
    }
]

class Event(BaseModel):
    id: int
    title: str
    direction: str
    seats: int
    status: str

@app.get("/api/events", response_model=list[Event])
def get_events():
    return events

@app.get("/api/events/open", response_model=list[Event])
def get_open_events():
    open_events = [event for event in events if event["status"] == "Открыта"]
    return open_events

@app.get("/", response_class=HTMLResponse)
def get_index(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="index.html",
        context={"events": events}
    )