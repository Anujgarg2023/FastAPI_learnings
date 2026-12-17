from fastapi import FastAPI, HTTPException
app= FastAPI()

# without http exception
@app.get("/user/{user_id}")
def show(user_id: int ):
    if user_id in [1,2,3]:
        return {"Id":user_id}
# if id =5 then it return none with status code 200(success)


# with http exception
@app.get("/items/{item_id}")
def show_item(item_id:int):
    if item_id in [1,2,3]:
        return {"ID":item_id}
    raise HTTPException(status_code = 404,detail = "Id not Found")
# if id =5 then it returns the details message and return status code 404(id not found)
