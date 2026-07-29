
from fastapi import FastAPI, Request
from fastapi.templating import Jinja2Templates
from fastapi.staticfiles import StaticFiles

app = FastAPI()
app.mount("/static", StaticFiles(directory="static"), name="static")

apis = "Your message"
po = "This is a sample post message for the home page."

templates = Jinja2Templates(directory="templates")

posts: list[dict]=[
{
"author": "Hasan",
"date_created": "july",
"message": po,
}
]

@app.get("/")
def home(request: Request):
    return templates.TemplateResponse(
        request, 
        "home.html", 
        {"posts": posts,
        "title":"home_page",
        "request": request,})