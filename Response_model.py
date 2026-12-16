# response model means data sent by api to client 
# we can hide sensitive data like pass
from fastapi import FastAPI
from pydantic import BaseModel
app= FastAPI()
# actual structure of data 
class USER(BaseModel):
    name : str
    age:int
    password:str

# structure of response data
class RESPONSE_USER(BaseModel):
    name : str    
    age:int


@app.get("/users", response_model = RESPONSE_USER)
def show():
   return {
       "name":"MOHIT",
       "age":20,
       "password":"NINDJOJSZOJMO"
   } 