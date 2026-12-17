from fastapi import FastAPI
from pydantic import BaseModel,Field

app= FastAPI()

class USER(BaseModel):
    name :str=Field(min_length = 3)
    age :int=Field(ge=18,le=50)

@app.get("/users",response_model = USER)
def show():
    return { "name":"mohit",
            "age":15,
            "password":"fninidnnckn"}    
# it will give errror as age is less than 18 