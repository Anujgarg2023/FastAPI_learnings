from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class Address(BaseModel):
    Hno:int
    city:str
    state:str

class User(BaseModel):
    name:str
    age:int
    address:Address

@app.post("/create-user")
def create_user(user:User):
    return {
        "Data":user
    }


