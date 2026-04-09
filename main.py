from fastapi import FastAPI
from pydantic import BaseModel


app = FastAPI()


Auth = "auth"


class User(BaseModel):
    name: str
    email: str
    avatar: str
    about: str
    age: int


class Chat(BaseModel):
    User
    message: str
    read: bool
    read_time: int
    is_activate: bool


@app.post(f"/{Auth}/login")
def login():
    return ...


@app.post(f"/{Auth}/register")
def register():
    return ...


@app.post(f"/{Auth}/verify") # EMAIL VERIFY 
def verify():
    return ...

