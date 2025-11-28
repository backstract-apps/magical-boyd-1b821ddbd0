from sqlalchemy.orm import Session, aliased
from database import SessionLocal
from sqlalchemy import and_, or_
from typing import *
from fastapi import Request, UploadFile, HTTPException
import models, schemas
import boto3
import jwt
from datetime import datetime
import requests
import math
import random
import asyncio
from pathlib import Path


def convert_to_datetime(date_string):
    if date_string is None:
        return None
    from fastapi import HTTPException

    if "T" in date_string:
        try:
            return datetime.fromisoformat(date_string.replace("Z", "+00:00"))
        except ValueError:
            date_part = date_string.split("T")[0]
            try:
                return datetime.strptime(date_part, "%Y-%m-%d")
            except ValueError:
                raise HTTPException(
                    status_code=422,
                    detail=f"Improper format in datetime: {date_string}",
                )
    else:
        try:
            return datetime.strptime(date_string, "%Y-%m-%d")
        except ValueError:
            raise HTTPException(
                status_code=422, detail=f"Improper format in datetime: {date_string}"
            )


async def get_students(db: Session):

    query = db.query(models.Students)

    students_all = query.all()
    students_all = (
        [new_data.to_dict() for new_data in students_all]
        if students_all
        else students_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"students_all": students_all},
    }
    return res


async def get_students_id(db: Session, id: int):

    query = db.query(models.Students)
    query = query.filter(and_(models.Students.id == id))

    students_one = query.first()

    students_one = (
        (
            students_one.to_dict()
            if hasattr(students_one, "to_dict")
            else vars(students_one)
        )
        if students_one
        else students_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"students_one": students_one},
    }
    return res


async def get_teachers(db: Session):

    query = db.query(models.Teachers)

    teachers_all = query.all()
    teachers_all = (
        [new_data.to_dict() for new_data in teachers_all]
        if teachers_all
        else teachers_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"teachers_all": teachers_all},
    }
    return res


async def get_attendances_id(db: Session, id: int):

    query = db.query(models.Attendances)
    query = query.filter(and_(models.Attendances.id == id))

    attendances_one = query.first()

    attendances_one = (
        (
            attendances_one.to_dict()
            if hasattr(attendances_one, "to_dict")
            else vars(attendances_one)
        )
        if attendances_one
        else attendances_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"attendances_one": attendances_one},
    }
    return res


async def put_attendances_id(db: Session, raw_data: schemas.PutAttendancesId):
    id: int = raw_data.id
    enrollment_id: int = raw_data.enrollment_id
    attendance_date: datetime.date = convert_to_datetime(raw_data.attendance_date)
    status: str = raw_data.status

    query = db.query(models.Attendances)
    query = query.filter(and_(models.Attendances.id == id))
    attendances_edited_record = query.first()

    if attendances_edited_record:
        for key, value in {
            "id": id,
            "status": status,
            "enrollment_id": enrollment_id,
            "attendance_date": attendance_date,
        }.items():
            setattr(attendances_edited_record, key, value)

        db.commit()
        db.refresh(attendances_edited_record)

        attendances_edited_record = (
            attendances_edited_record.to_dict()
            if hasattr(attendances_edited_record, "to_dict")
            else vars(attendances_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"attendances_edited_record": attendances_edited_record},
    }
    return res


async def post_students(db: Session, raw_data: schemas.PostStudents):
    first_name: str = raw_data.first_name
    last_name: str = raw_data.last_name
    email: str = raw_data.email
    enrollment_date: datetime.date = convert_to_datetime(raw_data.enrollment_date)
    created_at: str = convert_to_datetime(raw_data.created_at)

    record_to_be_added = {
        "email": email,
        "last_name": last_name,
        "created_at": created_at,
        "first_name": first_name,
        "enrollment_date": enrollment_date,
    }
    new_students = models.Students(**record_to_be_added)
    db.add(new_students)
    db.commit()
    db.refresh(new_students)
    students_inserted_record = new_students.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"students_inserted_record": students_inserted_record},
    }
    return res


async def put_students_id(db: Session, raw_data: schemas.PutStudentsId):
    id: int = raw_data.id
    first_name: str = raw_data.first_name
    last_name: str = raw_data.last_name
    email: str = raw_data.email
    enrollment_date: datetime.date = convert_to_datetime(raw_data.enrollment_date)
    created_at: str = convert_to_datetime(raw_data.created_at)

    query = db.query(models.Students)
    query = query.filter(and_(models.Students.id == id))
    students_edited_record = query.first()

    if students_edited_record:
        for key, value in {
            "id": id,
            "email": email,
            "last_name": last_name,
            "created_at": created_at,
            "first_name": first_name,
            "enrollment_date": enrollment_date,
        }.items():
            setattr(students_edited_record, key, value)

        db.commit()
        db.refresh(students_edited_record)

        students_edited_record = (
            students_edited_record.to_dict()
            if hasattr(students_edited_record, "to_dict")
            else vars(students_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"students_edited_record": students_edited_record},
    }
    return res


async def delete_students_id(db: Session, id: int):

    query = db.query(models.Students)
    query = query.filter(and_(models.Students.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        students_deleted = record_to_delete.to_dict()
    else:
        students_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"students_deleted": students_deleted},
    }
    return res


async def delete_attendances_id(db: Session, id: int):

    query = db.query(models.Attendances)
    query = query.filter(and_(models.Attendances.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        attendances_deleted = record_to_delete.to_dict()
    else:
        attendances_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"attendances_deleted": attendances_deleted},
    }
    return res


async def get_courses_id(db: Session, id: int):

    query = db.query(models.Courses)
    query = query.filter(and_(models.Courses.id == id))

    courses_one = query.first()

    courses_one = (
        (
            courses_one.to_dict()
            if hasattr(courses_one, "to_dict")
            else vars(courses_one)
        )
        if courses_one
        else courses_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"courses_one": courses_one},
    }
    return res


async def post_courses(db: Session, raw_data: schemas.PostCourses):
    teacher_id: int = raw_data.teacher_id
    course_name: str = raw_data.course_name
    course_code: str = raw_data.course_code
    description: str = raw_data.description
    created_at: str = convert_to_datetime(raw_data.created_at)

    record_to_be_added = {
        "created_at": created_at,
        "teacher_id": teacher_id,
        "course_code": course_code,
        "course_name": course_name,
        "description": description,
    }
    new_courses = models.Courses(**record_to_be_added)
    db.add(new_courses)
    db.commit()
    db.refresh(new_courses)
    courses_inserted_record = new_courses.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"courses_inserted_record": courses_inserted_record},
    }
    return res


async def put_courses_id(db: Session, raw_data: schemas.PutCoursesId):
    id: int = raw_data.id
    teacher_id: int = raw_data.teacher_id
    course_name: str = raw_data.course_name
    course_code: str = raw_data.course_code
    description: str = raw_data.description
    created_at: str = convert_to_datetime(raw_data.created_at)

    query = db.query(models.Courses)
    query = query.filter(and_(models.Courses.id == id))
    courses_edited_record = query.first()

    if courses_edited_record:
        for key, value in {
            "id": id,
            "created_at": created_at,
            "teacher_id": teacher_id,
            "course_code": course_code,
            "course_name": course_name,
            "description": description,
        }.items():
            setattr(courses_edited_record, key, value)

        db.commit()
        db.refresh(courses_edited_record)

        courses_edited_record = (
            courses_edited_record.to_dict()
            if hasattr(courses_edited_record, "to_dict")
            else vars(courses_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"courses_edited_record": courses_edited_record},
    }
    return res


async def delete_courses_id(db: Session, id: int):

    query = db.query(models.Courses)
    query = query.filter(and_(models.Courses.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        courses_deleted = record_to_delete.to_dict()
    else:
        courses_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"courses_deleted": courses_deleted},
    }
    return res


async def get_teachers_id(db: Session, id: int):

    query = db.query(models.Teachers)
    query = query.filter(and_(models.Teachers.id == id))

    teachers_one = query.first()

    teachers_one = (
        (
            teachers_one.to_dict()
            if hasattr(teachers_one, "to_dict")
            else vars(teachers_one)
        )
        if teachers_one
        else teachers_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"teachers_one": teachers_one},
    }
    return res


async def post_teachers(db: Session, raw_data: schemas.PostTeachers):
    first_name: str = raw_data.first_name
    last_name: str = raw_data.last_name
    email: str = raw_data.email
    hire_date: datetime.date = convert_to_datetime(raw_data.hire_date)
    created_at: str = convert_to_datetime(raw_data.created_at)

    record_to_be_added = {
        "email": email,
        "hire_date": hire_date,
        "last_name": last_name,
        "created_at": created_at,
        "first_name": first_name,
    }
    new_teachers = models.Teachers(**record_to_be_added)
    db.add(new_teachers)
    db.commit()
    db.refresh(new_teachers)
    teachers_inserted_record = new_teachers.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"teachers_inserted_record": teachers_inserted_record},
    }
    return res


async def put_teachers_id(db: Session, raw_data: schemas.PutTeachersId):
    id: int = raw_data.id
    first_name: str = raw_data.first_name
    last_name: str = raw_data.last_name
    email: str = raw_data.email
    hire_date: datetime.date = convert_to_datetime(raw_data.hire_date)
    created_at: str = convert_to_datetime(raw_data.created_at)

    query = db.query(models.Teachers)
    query = query.filter(and_(models.Teachers.id == id))
    teachers_edited_record = query.first()

    if teachers_edited_record:
        for key, value in {
            "id": id,
            "email": email,
            "hire_date": hire_date,
            "last_name": last_name,
            "created_at": created_at,
            "first_name": first_name,
        }.items():
            setattr(teachers_edited_record, key, value)

        db.commit()
        db.refresh(teachers_edited_record)

        teachers_edited_record = (
            teachers_edited_record.to_dict()
            if hasattr(teachers_edited_record, "to_dict")
            else vars(teachers_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"teachers_edited_record": teachers_edited_record},
    }
    return res


async def delete_teachers_id(db: Session, id: int):

    query = db.query(models.Teachers)
    query = query.filter(and_(models.Teachers.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        teachers_deleted = record_to_delete.to_dict()
    else:
        teachers_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"teachers_deleted": teachers_deleted},
    }
    return res


async def post_enrollments(db: Session, raw_data: schemas.PostEnrollments):
    student_id: int = raw_data.student_id
    course_id: int = raw_data.course_id
    enrollment_date: datetime.date = convert_to_datetime(raw_data.enrollment_date)
    status: str = raw_data.status

    record_to_be_added = {
        "status": status,
        "course_id": course_id,
        "student_id": student_id,
        "enrollment_date": enrollment_date,
    }
    new_enrollments = models.Enrollments(**record_to_be_added)
    db.add(new_enrollments)
    db.commit()
    db.refresh(new_enrollments)
    enrollments_inserted_record = new_enrollments.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"enrollments_inserted_record": enrollments_inserted_record},
    }
    return res


async def delete_enrollments_id(db: Session, id: int):

    query = db.query(models.Enrollments)
    query = query.filter(and_(models.Enrollments.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        enrollments_deleted = record_to_delete.to_dict()
    else:
        enrollments_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"enrollments_deleted": enrollments_deleted},
    }
    return res


async def get_attendances(db: Session):

    query = db.query(models.Attendances)

    attendances_all = query.all()
    attendances_all = (
        [new_data.to_dict() for new_data in attendances_all]
        if attendances_all
        else attendances_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"attendances_all": attendances_all},
    }
    return res


async def post_grades(db: Session, raw_data: schemas.PostGrades):
    enrollment_id: int = raw_data.enrollment_id
    assignment_name: str = raw_data.assignment_name
    score: float = raw_data.score
    max_score: float = raw_data.max_score
    grade_date: datetime.date = convert_to_datetime(raw_data.grade_date)

    record_to_be_added = {
        "score": score,
        "max_score": max_score,
        "grade_date": grade_date,
        "enrollment_id": enrollment_id,
        "assignment_name": assignment_name,
    }
    new_grades = models.Grades(**record_to_be_added)
    db.add(new_grades)
    db.commit()
    db.refresh(new_grades)
    grades_inserted_record = new_grades.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"grades_inserted_record": grades_inserted_record},
    }
    return res


async def put_grades_id(db: Session, raw_data: schemas.PutGradesId):
    id: int = raw_data.id
    enrollment_id: int = raw_data.enrollment_id
    assignment_name: str = raw_data.assignment_name
    score: float = raw_data.score
    max_score: float = raw_data.max_score
    grade_date: datetime.date = convert_to_datetime(raw_data.grade_date)

    query = db.query(models.Grades)
    query = query.filter(and_(models.Grades.id == id))
    grades_edited_record = query.first()

    if grades_edited_record:
        for key, value in {
            "id": id,
            "score": score,
            "max_score": max_score,
            "grade_date": grade_date,
            "enrollment_id": enrollment_id,
            "assignment_name": assignment_name,
        }.items():
            setattr(grades_edited_record, key, value)

        db.commit()
        db.refresh(grades_edited_record)

        grades_edited_record = (
            grades_edited_record.to_dict()
            if hasattr(grades_edited_record, "to_dict")
            else vars(grades_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"grades_edited_record": grades_edited_record},
    }
    return res


async def delete_grades_id(db: Session, id: int):

    query = db.query(models.Grades)
    query = query.filter(and_(models.Grades.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        grades_deleted = record_to_delete.to_dict()
    else:
        grades_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"grades_deleted": grades_deleted},
    }
    return res


async def get_courses(db: Session):

    query = db.query(models.Courses)

    courses_all = query.all()
    courses_all = (
        [new_data.to_dict() for new_data in courses_all] if courses_all else courses_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"courses_all": courses_all},
    }
    return res


async def get_enrollments(db: Session):

    query = db.query(models.Enrollments)

    enrollments_all = query.all()
    enrollments_all = (
        [new_data.to_dict() for new_data in enrollments_all]
        if enrollments_all
        else enrollments_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"enrollments_all": enrollments_all},
    }
    return res


async def get_enrollments_id(db: Session, id: int):

    query = db.query(models.Enrollments)
    query = query.filter(and_(models.Enrollments.id == id))

    enrollments_one = query.first()

    enrollments_one = (
        (
            enrollments_one.to_dict()
            if hasattr(enrollments_one, "to_dict")
            else vars(enrollments_one)
        )
        if enrollments_one
        else enrollments_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"enrollments_one": enrollments_one},
    }
    return res


async def get_grades(db: Session):

    query = db.query(models.Grades)

    grades_all = query.all()
    grades_all = (
        [new_data.to_dict() for new_data in grades_all] if grades_all else grades_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"grades_all": grades_all},
    }
    return res


async def get_grades_id(db: Session, id: int):

    query = db.query(models.Grades)
    query = query.filter(and_(models.Grades.id == id))

    grades_one = query.first()

    grades_one = (
        (grades_one.to_dict() if hasattr(grades_one, "to_dict") else vars(grades_one))
        if grades_one
        else grades_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"grades_one": grades_one},
    }
    return res


async def post_attendances(db: Session, raw_data: schemas.PostAttendances):
    enrollment_id: int = raw_data.enrollment_id
    attendance_date: datetime.date = convert_to_datetime(raw_data.attendance_date)
    status: str = raw_data.status

    record_to_be_added = {
        "status": status,
        "enrollment_id": enrollment_id,
        "attendance_date": attendance_date,
    }
    new_attendances = models.Attendances(**record_to_be_added)
    db.add(new_attendances)
    db.commit()
    db.refresh(new_attendances)
    attendances_inserted_record = new_attendances.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"attendances_inserted_record": attendances_inserted_record},
    }
    return res


async def put_enrollments_id(db: Session, raw_data: schemas.PutEnrollmentsId):
    id: int = raw_data.id
    student_id: int = raw_data.student_id
    course_id: int = raw_data.course_id
    enrollment_date: datetime.date = convert_to_datetime(raw_data.enrollment_date)
    status: str = raw_data.status

    query = db.query(models.Enrollments)
    query = query.filter(and_(models.Enrollments.id == id))
    enrollments_edited_record = query.first()

    if enrollments_edited_record:
        for key, value in {
            "id": id,
            "status": status,
            "course_id": course_id,
            "student_id": student_id,
            "enrollment_date": enrollment_date,
        }.items():
            setattr(enrollments_edited_record, key, value)

        db.commit()
        db.refresh(enrollments_edited_record)

        enrollments_edited_record = (
            enrollments_edited_record.to_dict()
            if hasattr(enrollments_edited_record, "to_dict")
            else vars(enrollments_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"enrollments_edited_record": enrollments_edited_record},
    }
    return res
