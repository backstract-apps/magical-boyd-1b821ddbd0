from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple

import re

class Students(BaseModel):
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    email: Optional[str]=None
    enrollment_date: Optional[datetime.date]=None
    created_at: Optional[Any]=None


class ReadStudents(BaseModel):
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    email: Optional[str]=None
    enrollment_date: Optional[datetime.date]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True


class Teachers(BaseModel):
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    email: Optional[str]=None
    hire_date: Optional[datetime.date]=None
    created_at: Optional[Any]=None


class ReadTeachers(BaseModel):
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    email: Optional[str]=None
    hire_date: Optional[datetime.date]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True


class Courses(BaseModel):
    teacher_id: Optional[int]=None
    course_name: Optional[str]=None
    course_code: Optional[str]=None
    description: Optional[str]=None
    created_at: Optional[Any]=None


class ReadCourses(BaseModel):
    teacher_id: Optional[int]=None
    course_name: Optional[str]=None
    course_code: Optional[str]=None
    description: Optional[str]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True


class Enrollments(BaseModel):
    student_id: Optional[int]=None
    course_id: Optional[int]=None
    enrollment_date: Optional[datetime.date]=None
    status: Optional[str]=None


class ReadEnrollments(BaseModel):
    student_id: Optional[int]=None
    course_id: Optional[int]=None
    enrollment_date: Optional[datetime.date]=None
    status: Optional[str]=None
    class Config:
        from_attributes = True


class Grades(BaseModel):
    enrollment_id: Optional[int]=None
    assignment_name: Optional[str]=None
    score: Optional[float]=None
    max_score: Optional[float]=None
    grade_date: Optional[datetime.date]=None


class ReadGrades(BaseModel):
    enrollment_id: Optional[int]=None
    assignment_name: Optional[str]=None
    score: Optional[float]=None
    max_score: Optional[float]=None
    grade_date: Optional[datetime.date]=None
    class Config:
        from_attributes = True


class Attendances(BaseModel):
    enrollment_id: Optional[int]=None
    attendance_date: Optional[datetime.date]=None
    status: Optional[str]=None


class ReadAttendances(BaseModel):
    enrollment_id: Optional[int]=None
    attendance_date: Optional[datetime.date]=None
    status: Optional[str]=None
    class Config:
        from_attributes = True




class PutAttendancesId(BaseModel):
    id: Optional[int]=None
    enrollment_id: Optional[int]=None
    attendance_date: Optional[Any]=None
    status: Optional[str]=None

    class Config:
        from_attributes = True



class PostStudents(BaseModel):
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    email: Optional[str]=None
    enrollment_date: Optional[Any]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutStudentsId(BaseModel):
    id: Optional[int]=None
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    email: Optional[str]=None
    enrollment_date: Optional[Any]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostCourses(BaseModel):
    teacher_id: Optional[int]=None
    course_name: Optional[str]=None
    course_code: Optional[str]=None
    description: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutCoursesId(BaseModel):
    id: Optional[int]=None
    teacher_id: Optional[int]=None
    course_name: Optional[str]=None
    course_code: Optional[str]=None
    description: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostTeachers(BaseModel):
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    email: Optional[str]=None
    hire_date: Optional[Any]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutTeachersId(BaseModel):
    id: Optional[int]=None
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    email: Optional[str]=None
    hire_date: Optional[Any]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostEnrollments(BaseModel):
    student_id: Optional[int]=None
    course_id: Optional[int]=None
    enrollment_date: Optional[Any]=None
    status: Optional[str]=None

    class Config:
        from_attributes = True



class PostGrades(BaseModel):
    enrollment_id: Optional[int]=None
    assignment_name: Optional[str]=None
    score: Optional[Any]=None
    max_score: Optional[Any]=None
    grade_date: Optional[Any]=None

    class Config:
        from_attributes = True



class PutGradesId(BaseModel):
    id: Optional[int]=None
    enrollment_id: Optional[int]=None
    assignment_name: Optional[str]=None
    score: Optional[Any]=None
    max_score: Optional[Any]=None
    grade_date: Optional[Any]=None

    class Config:
        from_attributes = True



class PostAttendances(BaseModel):
    enrollment_id: Optional[int]=None
    attendance_date: Optional[Any]=None
    status: Optional[str]=None

    class Config:
        from_attributes = True



class PutEnrollmentsId(BaseModel):
    id: Optional[int]=None
    student_id: Optional[int]=None
    course_id: Optional[int]=None
    enrollment_date: Optional[Any]=None
    status: Optional[str]=None

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetStudentsIdQueryParams(BaseModel):
    """Query parameter validation for get_students_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetAttendancesIdQueryParams(BaseModel):
    """Query parameter validation for get_attendances_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteStudentsIdQueryParams(BaseModel):
    """Query parameter validation for delete_students_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteAttendancesIdQueryParams(BaseModel):
    """Query parameter validation for delete_attendances_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetCoursesIdQueryParams(BaseModel):
    """Query parameter validation for get_courses_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteCoursesIdQueryParams(BaseModel):
    """Query parameter validation for delete_courses_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetTeachersIdQueryParams(BaseModel):
    """Query parameter validation for get_teachers_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteTeachersIdQueryParams(BaseModel):
    """Query parameter validation for delete_teachers_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteEnrollmentsIdQueryParams(BaseModel):
    """Query parameter validation for delete_enrollments_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteGradesIdQueryParams(BaseModel):
    """Query parameter validation for delete_grades_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetEnrollmentsIdQueryParams(BaseModel):
    """Query parameter validation for get_enrollments_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetGradesIdQueryParams(BaseModel):
    """Query parameter validation for get_grades_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
