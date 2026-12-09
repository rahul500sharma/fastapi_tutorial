from fastapi import FastAPI
from typing import Optional

from pydantic import BaseModel

app = FastAPI()


@app.get("/")
def read_root():
    return {"Message": "Hello World!!"}


@app.get("/greet")
def greet():
    return {"Message": "Hello from greet!"}


@app.get("/greet/")
def greet_name(name: str, age: int = 0):
    return {"Message": f"Hello {name}! You are {age}."}


class Student(BaseModel):
    name: str
    age: int
    roll: int


@app.post("/create_student")
def create_student(student: Student):
    return {"Message": f"Student {student.name} created successfully!"}
