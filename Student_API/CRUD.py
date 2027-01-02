# We will create a student api that stores student information in database
from fastapi import FastAPI,Depends, HTTPException
from pydantic import BaseModel
from sqlalchemy import create_engine,Column,INT,String
from sqlalchemy.orm import declarative_base,sessionmaker,session


app=FastAPI()

#creating engine
DATABASE_URL="sqlite:///./student.db"
Engine = create_engine(DATABASE_URL,connect_args={"check_same_thread":False})

# creating table structure
BASE = declarative_base()
class STUDENT(BASE):
    __tablename__="STUDENTS"
    ID= Column(INT,primary_key = True)
    NAME= Column(String)
    AGE= Column(INT)

#create table
BASE.metadata.create_all(bind=Engine)

# creating session for each API endpoint
SessionLocal= sessionmaker(bind = Engine)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()   

# class to validate data from user ie respose data
class Validate_Student(BaseModel):
    name :str
    age:int

# add a student data
@app.post("/student")
def add_student(student_data:Validate_Student,db:session=Depends(get_db)):
    add_data = STUDENT(NAME=student_data.name,AGE=student_data.age)
    db.add(add_data)
    db.commit()
    db.refresh(add_data)
    return {"message":"Data added Successfully",
            "Added_ID":add_data.ID,
            "Added_NAME":add_data.NAME,
            "Added_AGE":add_data.AGE
            }

# read all data in table
@app.get("/student")
def show_all(db:session=Depends(get_db)):
    data = db.query(STUDENT).all()
    if not data:
        raise HTTPException(status_code = 404,detail = "Data not found")
    return{
        "Data":data
    }

# read data specific to id
@app.get("/student/{s_id}")
def show_id(s_id:int,db:session=Depends(get_db)):
    data = db.query(STUDENT).filter(s_id==STUDENT.ID).first()
    if not data:
        raise HTTPException(status_code = 404,detail = "Data not found")
    return{
        "Data":data
    }

#update information specific to id 
@app.put("/student/{s_id}")
def update(s_id:int, student_data:Validate_Student ,db:session=Depends(get_db)):
    curr_data = db.query(STUDENT).filter(s_id==STUDENT.ID).first()
    if not curr_data:
            raise HTTPException(status_code = 404,detail = "Data not found")
    curr_data.NAME= student_data.name
    curr_data.AGE= student_data.age

    db.commit()
    db.refresh(curr_data)
    return{
        "message":"Data Updated Successfully",
        "UPdated Data":curr_data
    }

# delete data of a particular id
@app.delete("/student/{s_id}")
def delete_student(s_id:int ,db:session=Depends(get_db) ):
    data = db.query(STUDENT).filter(s_id==STUDENT.ID).first()
    if not data:
            raise HTTPException(status_code = 404,detail = "Data not found")            
    db.delete(data)
    db.commit()
    return{"message":"data deleted successfully"}


