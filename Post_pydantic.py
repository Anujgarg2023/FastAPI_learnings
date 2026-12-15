from fastapi import FastAPI
from pydantic import BaseModel
app = FastAPI()

# Post API
@app.post("/create-user")
def create_user(name:str,age :int):
    return {
        "name":name,
        "age":age
    }

# Request Body as a Dictionary
@app.post("/create-book")
def create_book(book:dict):
    return{
        "mesage":"Book Created Successfully",
        "data":book
    }


#use pydantic for data validation
class product(BaseModel):          # pydantic Structure for product 
    name :str
    price:int

@app.post("/create-product")
def create_product(prod:product):
    return{
        "mesage":"Book Created Successfully",
        "data":prod
    }





