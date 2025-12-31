from typing import Optional
from pydantic import BaseModel, ConfigDict


class BlogBase(BaseModel):
    title: str
    body: str

class Blog(BlogBase):
    model_config = ConfigDict(from_attributes=True)
    
class User(BaseModel):
    name: str
    email: str
    password: str

class BlogShow(BaseModel):
    title: str
    body: str
    model_config = ConfigDict(from_attributes=True)

class ShowUser(BaseModel):
    name: str
    email: str   
    blogs: list[BlogShow] = []
    model_config = ConfigDict(from_attributes=True)

class ShowUserWithoutBlogs(BaseModel):
    name: str
    email: str
    model_config = ConfigDict(from_attributes=True)

class showBlog(Blog):
    title: str
    body: str
    creator: ShowUserWithoutBlogs

    model_config = ConfigDict(from_attributes=True)

class Login(BaseModel):
    username: str
    password: str

class Token(BaseModel):
    access_token: str
    token_type: str

class TokenData(BaseModel):
    username: Optional[str] = None           