from fastapi import FastAPI
app= FastAPI()

# Query Param : /users?name = mohit
@app.get("/users")
def user_info(name):
    return {"name " :name }

# Optional  Param : giving value as None
@app.get("/products")
def product_info(name :str = None):
    return {"Name": name}

# default Param - giving a default value to param
@app.get("/items")
def item_info(price : int = 10):
    return{"price":price}

#Multiple Param
@app.get("/catlog")
def catlog_info(name:str=None, price:int =0):
    return {
        "name":name,
        "price":price
    }
        