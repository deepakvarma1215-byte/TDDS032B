from fastapi import FastAPI
app=FastAPI()
@app.get("/")
def home():
    return{
    "message":"Welcome to FastAPI"
    }
@app.get("/students")
def get_students():
    students=[{"id":1,
    "name":"Ritesh",
    "course":"AI"},

    {"id":2,
    "name":"Deepak",
    "course":"Data Science"},

    {"id":3,
    "name":"Chandan",
    "course":"BTECH"}
    ]
    return students