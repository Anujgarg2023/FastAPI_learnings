from fastapi import FastAPI,Request
from fastapi.responses import JSONResponse

app= FastAPI()
Students ={1:"Ram",2:"Mohan"}

# exception handler for DIVISION by Zero
@app.exception_handler(ZeroDivisionError)
def division_handler(request:Request,exc:ZeroDivisionError):
    return JSONResponse(
        status_code =400,
        content={"message":"Division by zero"}
    )

# exception handler for key error
@app.exception_handler(KeyError)
def key_handler(request:Request,exc:KeyError):
    return JSONResponse(
        status_code=404,
        content = {"message":"Data not found"}
    )

@app.get("/divide/{a}/{b}")
def divide(a:int,b:int):
    ans = a/b
    return {"result":ans}

@app.get("/users/{user_id}")
def show(user_id:int):
    data =Students[user_id]
    return {
        "data":data
    }

