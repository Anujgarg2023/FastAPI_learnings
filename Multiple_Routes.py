from fastapi import FastAPI

app= FastAPI()

#Home route 
@app.get("/")
def home():
    return {"It is home page"}

# About Route
@app.get("/about")
def about_fun():
    return {"It is about Page"}

# user route
@app.get("/user")
def user_fun():
    return {"NAme":["ram","Mohan","Rohit"]}


# we can give any type of data but fastapi convert it in json format s


