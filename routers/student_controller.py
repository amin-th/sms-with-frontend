# ==========================================
# Router / Controller  ->  The API URLs
# ==========================================
from typing import List

from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from db import get_db
from service.student_service import StudentService
from utils.schema import StudentCreate, StudentUpdate, StudentResponse

router = APIRouter(prefix="/students", tags=["Student"])


@router.get("", response_model=List[StudentResponse])
def get_all_students(db: Session = Depends(get_db)):
    return StudentService(db).get_students()


@router.get("/{roll}", response_model=StudentResponse)
def get_one_student(roll: int, db: Session = Depends(get_db)):
    return StudentService(db).get_student(roll)


@router.post("", response_model=StudentResponse, status_code=status.HTTP_201_CREATED)
def add_student(payload: StudentCreate, db: Session = Depends(get_db)):
    return StudentService(db).add_student(payload)


@router.patch("/{roll}", response_model=StudentResponse)
def update_student(roll: int, payload: StudentUpdate, db: Session = Depends(get_db)):
    return StudentService(db).update_student(roll, payload)


@router.delete("/{roll}", status_code=status.HTTP_204_NO_CONTENT)
def delete_student(roll: int, db: Session = Depends(get_db)):
    StudentService(db).delete_student(roll)
