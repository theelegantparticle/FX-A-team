import reflex as rx
from sqlmodel import Field, Relationship, select, SQLModel
from typing import List, Optional
from random import randint

class Classes(SQLModel, table=True):
    id : int =Field(default=None, primary_key=True)
    students: List["Students"] = Relationship(back_populates="stclass")
    classname: str
    schoolname: str
    code: int=Field(default=None, unique=True, index=True)

class Students(SQLModel, table=True):
    stclass: Optional["Classes"] = Relationship(back_populates="students")
    id : int =Field(default=None, primary_key=True)
    studentname : str
    class_id: int=Field(foreign_key="classes.id")

class UserSession(rx.State):
    current_class_id: int = 0
    username: str = ""

class TeacherAddClasses(UserSession):
    classname: str = ""
    schoolname: str = ""
    st_code: int = 0
    teachername:str =""
    class_created: bool = False
    code: int = 0
    newname: str =""
    @rx.event
    def set_schoolname(self, value: str):
        self.schoolname = value
        self.class_created = False

    @rx.event
    def set_classname(self, value: str):
        self.classname = value
        self.class_created = False

    @rx.event
    def set_st_code(self, value: str):
        self.st_code = int(value)
    @rx.event
    def set_st_name(self, value:str):
        self.newname = value
    @rx.event
    def set_teach_name(self, value:str):
        self.teachername = value
    @rx.event
    def create_class(self):
        try:
            classcode=randint(100000, 999999)
        except:
            classcode=randint(100000, 999999)
        new_class = Classes(
            classname=self.classname,
            schoolname=self.schoolname,
            code=classcode
        )
        with rx.session() as session:
            session.add(new_class)
            session.commit()
            session.refresh(new_class)
            self.current_class_id = new_class.id
        self.class_created = True
        self.code = classcode
        return rx.redirect("/teachhome")
    @rx.event
    def join_class(self, newname, st_code: int):
        query = select(Classes).where(Classes.code == (st_code))
        with rx.session() as session:
            result=session.exec(query).first()
            if result:
                new_student=Students(class_id=result.id, studentname=newname)
                session.add(new_student)
                session.commit()
                self.current_class_id = result.id
                self.username = newname
                return rx.redirect("/studhome")
            else:
                self.current_class_id = 0
                self.username = ""
                return