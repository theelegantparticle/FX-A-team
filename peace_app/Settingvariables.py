import reflex as rx
from sqlmodel import Field, Relationship, select
from typing import List, Optional
from random import randint


class Classes(rx.Model, table=True):
    id : int =Field(default=None, primary_key=True)
    students: List["Students"] = Relationship(back_populates="stclass")
    classname: str
    schoolname: str
    code: int=Field(default=None, unique=True, index=True)


class Students(rx.Model, table=True):
    stclass: Optional["Classes"] = Relationship(back_populates="students")
    id : int =Field(default=None, primary_key=True)
    class_id: int=Field(foreign_key="classes.id")


class TeacherAddClasses(rx.State):
    classname: str = ""
    schoolname: str = ""
    st_code: int = 0
    @rx.event
    def set_schoolname(self, value: str):
        self.schoolname = value
    @rx.event
    def set_classname(self, value: str):
        self.classname = value
    @rx.event
    def set_st_code(self, value: int):
        self.st_code = value
    def create_class(self):
        new_class = Classes(
            classname=self.classname,
            schoolname=self.schoolname,
            code=randint(100000, 999999)
        )
        with rx.session() as session:
            session.add(new_class)
            session.commit()

    def join_class(self, st_code: int):
        query=select(Classes).where(Classes.code==st_code)
        with rx.session() as session:
            result=session.exec(query).first()
            if result:
                new_student=Students(class_id=result.id)
                session.add(new_student)
                session.commit()
                return True
            else:
                return False