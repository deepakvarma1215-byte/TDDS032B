from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()


class Product(BaseModel):
    product_id: int
    product_name: str


class Order(BaseModel):
    order_id: int
    order_name: str
    product: Product


class Student(BaseModel):
    name: str
    age: int
    email: str
    order: Order
    
@app.post("/students")
def create_student(student: Student):

    return {
        "message": "Student Registered Successfully",
        "student": student
    }