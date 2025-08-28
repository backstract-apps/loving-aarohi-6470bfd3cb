from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple

import re

class Students(BaseModel):
    name: Optional[str]=None
    contact_info: Optional[str]=None


class ReadStudents(BaseModel):
    name: Optional[str]=None
    contact_info: Optional[str]=None
    class Config:
        from_attributes = True


class Teachers(BaseModel):
    name: Optional[str]=None
    contact_info: Optional[str]=None


class ReadTeachers(BaseModel):
    name: Optional[str]=None
    contact_info: Optional[str]=None
    class Config:
        from_attributes = True


class Subjects(BaseModel):
    name: Optional[str]=None
    description: Optional[str]=None


class ReadSubjects(BaseModel):
    name: Optional[str]=None
    description: Optional[str]=None
    class Config:
        from_attributes = True


class Classes(BaseModel):
    subject_id: Optional[int]=None
    teacher_id: Optional[int]=None


class ReadClasses(BaseModel):
    subject_id: Optional[int]=None
    teacher_id: Optional[int]=None
    class Config:
        from_attributes = True


class Enrollments(BaseModel):
    student_id: Optional[int]=None
    class_id: Optional[int]=None


class ReadEnrollments(BaseModel):
    student_id: Optional[int]=None
    class_id: Optional[int]=None
    class Config:
        from_attributes = True


class Grades(BaseModel):
    enrollment_id: Optional[int]=None
    grade_value: Optional[str]=None


class ReadGrades(BaseModel):
    enrollment_id: Optional[int]=None
    grade_value: Optional[str]=None
    class Config:
        from_attributes = True




class PutClassesClassId(BaseModel):
    class_id: Optional[int]=None
    subject_id: Optional[int]=None
    teacher_id: Optional[int]=None

    class Config:
        from_attributes = True



class PutStudentsStudentId(BaseModel):
    student_id: Optional[int]=None
    name: Optional[str]=None
    contact_info: Optional[str]=None

    class Config:
        from_attributes = True



class PostStudents(BaseModel):
    name: Optional[str]=None
    contact_info: Optional[str]=None

    class Config:
        from_attributes = True



class PostTeachers(BaseModel):
    name: Optional[str]=None
    contact_info: Optional[str]=None

    class Config:
        from_attributes = True



class PutTeachersTeacherId(BaseModel):
    teacher_id: Optional[int]=None
    name: Optional[str]=None
    contact_info: Optional[str]=None

    class Config:
        from_attributes = True



class PutSubjectsSubjectId(BaseModel):
    subject_id: Optional[int]=None
    name: Optional[str]=None
    description: Optional[str]=None

    class Config:
        from_attributes = True



class PostSubjects(BaseModel):
    name: Optional[str]=None
    description: Optional[str]=None

    class Config:
        from_attributes = True



class PostClasses(BaseModel):
    subject_id: Optional[int]=None
    teacher_id: Optional[int]=None

    class Config:
        from_attributes = True



class PostEnrollments(BaseModel):
    student_id: Optional[int]=None
    class_id: Optional[int]=None

    class Config:
        from_attributes = True



class PutEnrollmentsEnrollmentId(BaseModel):
    enrollment_id: Optional[int]=None
    student_id: Optional[int]=None
    class_id: Optional[int]=None

    class Config:
        from_attributes = True



class PostGrades(BaseModel):
    enrollment_id: Optional[int]=None
    grade_value: Optional[str]=None

    class Config:
        from_attributes = True



class PutGradesGradeId(BaseModel):
    grade_id: Optional[int]=None
    enrollment_id: Optional[int]=None
    grade_value: Optional[str]=None

    class Config:
        from_attributes = True



class PostStudents(BaseModel):
    name: Optional[str]=None
    contact_info: Optional[str]=None

    class Config:
        from_attributes = True

