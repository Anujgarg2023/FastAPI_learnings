from fastapi import FastAPI,Request
import time

app = FastAPI()

@app.middleware("http")
async def my_middleware(request:Request,call_next):

    start_time = time.time()
    print("Request Recieved",start_time)

    response = await call_next(request)

    process_time = time.time() -start_time

    print("request Completed and response generated",process_time)

    return response

@app.get("/users")
def show():
    return {"Name":"ram,mohan,sham"}
