#authorization using dependency injection
from fastapi import FastAPI,HTTPException,Header,Depends

# we call header to store and take token from it 
app = FastAPI()

def verify_token(token:str=Header()):
    if token == "ram123":
        return{"User":"Authenticated"}
    else:
        raise HTTPException(status_code = 401,
                        detail = "User not Authorized")


@app.get("/users")
def show_user(data=Depends(verify_token)):
    return {
        "User":data
    }
        