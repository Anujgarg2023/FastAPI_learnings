#  in this we will create a Todo Api with create , read , update and delete option
# Instead of using any database we will use a list to store ( id, content , status)
from fastapi import FastAPI
from pydantic import BaseModel

app= FastAPI()

# List for storing todo data 
Data =[]

# structure for todo 
class schema(BaseModel):
    id:int
    content:str
    status:bool

#Create operation: Add todo details 
#use POST
@app.post("/create-todo")
def create_todo(data:schema):
    Data.append(data)
    return {"New To-do Created"}

# Read : read all todo data
#use get
@app.get("/create-todo")
def show_all():
    return Data


# Read: read todo specific to id 
@app.get("/create-todo/{todo_id}")
def show(todo_id:int):
    for i in Data:
        if i.id == todo_id:
            return i
    return {"Error":"Id not Correct"}


#Update - update all detail of todo by specific id
#use put method
@app.put("/create-todo/{todo_id}")
def update(todo_id:int,new_data:schema):
    for index ,i in enumerate(Data):
        if i.id == todo_id:
            Data[index]=new_data
            return {f"To-do Data updated for {todo_id} at index ":index}
    return {"Error": "Id not found"}


#delete - delete all detail of todo by specific id
# use delete 
@app.delete("/create-todo/{todo_id}")
def del_todo(todo_id :int):
    for index,i in enumerate(Data):
        if i.id== todo_id:
            Data.pop(index)
            return {f"To do Data deleted for {todo_id} at index":index}
    return {"Error": "Id not found"}




