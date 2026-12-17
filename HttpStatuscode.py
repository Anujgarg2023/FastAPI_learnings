# whenever a client send a request to api the server send back the response with status code indicating whether request is successful or there is some erroe
from fastapi import FastAPI, status

app = FastAPI()

# post api with custom status code
@app.post("/user",status_code = 201)
def create_user():
    return { "Response":"User Created Successfully"}
    
# get api with http status code
@app.get("/user",status_code = status.HTTP_200_OK)
def show():
    return {"name":"ram"}

"""
200 - ok
201 data created
204 - delete (api executed but no response body)
400- invalid request 
404 - data not found
422 - data validation
500 - internal server error 
"""
