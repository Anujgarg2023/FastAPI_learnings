from fastapi import FastAPI,HTTPException

app= FastAPI()

class USERNOTFOUND(HTTPException):
    def __init__(self):
        super().__init__(
            status_code=404,
            detail ="User Not Found "
        )

@app.get("/users/{user_id}")
def show_users(user_id:int):
    if user_id not in [1,2,3]:  
        raise USERNOTFOUND()
    return {
        "user Id":user_id
    }        