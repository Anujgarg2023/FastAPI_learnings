from fastapi import FastAPI, Depends
from sqlalchemy import create_engine,Column,Integer,String
from sqlalchemy.orm import declarative_base,sessionmaker,session

app= FastAPI()
# creation of engine to 
DATABASE_URL ="sqlite:///./database.db"
Engine= create_engine(
    DATABASE_URL,
    connect_args={"check_same_thread":False}
)

#create a base model/structure of table using python class  
Base= declarative_base()
class Student(Base):
    __tablename__="student"

    ID=Column(Integer ,primary_key=True)    
    NAME =Column(String)
    AGE =Column(Integer)

#to create this structure as table in db
Base.metadata.create_all(bind=Engine)

#creating session factory
SessionLocal = sessionmaker(bind=Engine)

# using factory to create session and store in db 
# get_db is dependency that an api endpoint must call to do operation in db
def get_db():
    db =SessionLocal()
    try:
        yield db
    finally:
        db.close()    

# creating a api to check db session
@app.get("/")
def show(db:session=Depends(get_db)):
    return {"db":db,
        "message": "Database Session created",
        "Status":"Success"
    }