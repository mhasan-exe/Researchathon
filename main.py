from fastapi import Depends, FastAPI, Form, HTTPException, Request, status
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from sqlalchemy import select
from sqlalchemy.orm import Session

from database import Base, engine, get_db
from schemas import PostCreate, PostResponse
import models

Base.metadata.create_all(bind=engine)

app = FastAPI()

app.mount("/static", StaticFiles(directory="static"), name="static")

templates = Jinja2Templates(directory="templates")


@app.get("/")
def home(request: Request, db: Session = Depends(get_db)):
    posts = db.scalars(select(models.Post).order_by(models.Post.date_posted.desc())).all()

    return templates.TemplateResponse(
        request,
        "home.html",
        {
            "posts": posts,
            "title": "Home Page",
        },
    )


@app.post("/submit")
def handle_form(request: Request, username: str = Form(...)):
    return templates.TemplateResponse(
        request,
        "result.html",
        {
            "username": username,
        },
    )


@app.get("/posts/{post_id}")
def get_post(request: Request, post_id: int, db: Session = Depends(get_db)):
    post = db.get(models.Post, post_id)

    if not post:
        return templates.TemplateResponse(
            request,
            "404.html",
            {
                "title": "Post Not Found",
            },
            status_code=404,
        )

    return templates.TemplateResponse(
        request,
        "post.html",
        {
            "post": post,
            "title": post.title,
        },
    )


@app.get("/posts")
def get_all_posts(request: Request, db: Session = Depends(get_db)):
    posts = db.scalars(
        select(models.Post).order_by(models.Post.date_posted.desc())
    ).all()

    return templates.TemplateResponse(
        request,
        "posts.html",
        {
            "posts": posts,
            "title": "All Posts",
        },
    )


@app.get("/api/posts", response_model=list[PostResponse])
def get_posts(db: Session = Depends(get_db)):
    return db.scalars(
        select(models.Post).order_by(models.Post.date_posted.desc())
    ).all()


@app.post(
    "/api/posts",
    response_model=PostResponse,
    status_code=status.HTTP_201_CREATED,
)
def create_post(
    post: PostCreate,
    db: Session = Depends(get_db),
):
    user = db.get(models.User, post.user_id)

    if not user:
        raise HTTPException(
            status_code=404,
            detail="User not found",
        )

    new_post = models.Post(
        title=post.title,
        content=post.content,
        user_id=post.user_id,
    )

    db.add(new_post)
    db.commit()
    db.refresh(new_post)

    return new_post


@app.get("/api/posts/{post_id}", response_model=PostResponse)
def get_post_api(
    post_id: int,
    db: Session = Depends(get_db),
):
    post = db.get(models.Post, post_id)

    if not post:
        raise HTTPException(
            status_code=404,
            detail="Post not found",
        )

    return post