from typing import Optional
from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

@app.get("/blogs")
def index(limit=10, published:bool=True,sort: Optional[str]=None):
    if published:
        return {'data': f'{limit} published blogs from the db'}
    else:
        return {'data': f'{limit} blogs from the db'}

@app.get("/blogs/unpublished")
def unpublised():
    return {'data': 'unpublised blogs'}

@app.get("/about")
def about():
    return {'data': {'about page': 'This is a simple FastAPI application.'}}

@app.get("/blogs/{id}")
def get_blog(id: int):
    return {'data': {'blog_id': id}}

@app.get("/blogs/{id}/comments")
def comments(id, limit=10):
    return {"data": {'1', '2', '3'} }

class Blog(BaseModel):
    title: str
    body: str
    published: Optional[bool]


@app.post("/blogs")
def create_blog(request: Blog):

    return {'data': f'blog is created with title as {request.title}'}  