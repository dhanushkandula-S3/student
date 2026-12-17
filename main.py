from fastapi import FastAPI, Depends, HTTPException
from database import Base, engine, get_db
from schemas import studentcreate, studentresponse
from sqlalchemy.orm import Session

import crud

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="student API",
    description="Student Management CRUD Application",
    version="1.0"
)

@app.get("/students",response_model=list[studentresponse])
def get_students(db:Session=Depends(get_db)):
    return crud.get_students(db)
@app.post("/students",response_model=studentresponse)
def insert_student(student:studentcreate,db:Session=Depends(get_db)):
    return crud.insert_student(db,student)
@app.get("/students/{id}",response_model=studentresponse)
def student_by_id(id:int,db:Session=Depends(get_db)):
    db_student = crud.student_by_id(db,id)
    if db_student is None:
        raise HTTPException(status_code=404,detail="Student not found")
    return db_student
@app.put("/students/{id}",response_model=studentresponse)
def update_student(id:int,student:studentcreate,db:Session=Depends(get_db)):
    db_student = crud.update_student(db,id,student)
    if db_student is None:
        raise HTTPException(status_code=404,detail="Student not found")
    return db_student
@app.delete("/students/{id}")
def delete_student(id:int,db:Session=Depends(get_db)):
    db_student = crud.delete_student(db,id)
    if db_student is None:
        raise HTTPException(status_code=404,detail="Student not found")
    return {"message":"Student deleted successfully"}