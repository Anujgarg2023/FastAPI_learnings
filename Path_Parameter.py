# Dynamic Routing using Path Para

from fastapi import FastAPI
app= FastAPI()

@app.get("/user/{user_id}")
def get_userid(user_id):
    return {"User Id":user_id}

# data validation using path parameter 

@app.get("/product/{prod_id}")
def get_prodid(prod_id:int):  # check if int value is provided in prod_id else return error
    return {"PRoduct id": prod_id}

