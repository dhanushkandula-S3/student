from model import Student as Student
from schemas import studentcreate
from sqlalchemy.orm import Session


def calculate_grade(student_data: studentcreate) -> tuple[str, str]:
    average = (
        student_data.html
        + student_data.css
        + student_data.javascript
        + student_data.python
        + student_data.react
    ) // 5

    if average >= 70:
        return "A", "Pass"
    if average >= 60:
        return "B", "Pass"
    if average >= 50:
        return "C", "Pass"
    if average >= 40:
        return "D", "Pass"
    return "F", "Fail"


def get_students(db:Session):
    return db.query(Student).all()


def insert_student(db:Session, student_data: studentcreate):
    grade, result = calculate_grade(student_data)
    db_student = Student(
        name=student_data.name,
        courseName=student_data.courseName,
        html=student_data.html,
        css=student_data.css,
        javascript=student_data.javascript,
        python=student_data.python,
        react=student_data.react,
        grade=grade,
        result=result
    )
    db.add(db_student)
    db.commit()
    db.refresh(db_student)
    return db_student


def student_by_id(db:Session,id:int):
    return db.query(Student).filter(Student.id == id).first()


def update_student(db:Session, id:int, student_data:studentcreate):
    db_student = db.query(Student).filter(Student.id == id).first()
    if db_student:
        db_student.name = student_data.name
        db_student.courseName = student_data.courseName
        db_student.html = student_data.html
        db_student.css = student_data.css
        db_student.javascript = student_data.javascript
        db_student.python = student_data.python
        db_student.react = student_data.react
        db_student.grade, db_student.result = calculate_grade(student_data)
        db.commit()
        db.refresh(db_student)
    return db_student


def delete_student(db:Session,id:int):
    db_student = db.query(Student).filter(Student.id == id).first()
    if db_student:
        db.delete(db_student)
        db.commit()
    return db_student