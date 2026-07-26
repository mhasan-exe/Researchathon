
from fastapi import FastAPI, Request
from fastapi.templating import Jinja2Templates
apis = "Your message"
po = "po_era_uoy"

app = FastAPI()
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
    return templates.TemplateResponse(request, "home.html", {"posts": posts}, {"title":"home_page"})