import reflex as rx
from sqlmodel import Field, Relationship, select, SQLModel
from typing import List, Optional
from random import randint

class Classes(SQLModel, table=True):
    id : int =Field(default=None, primary_key=True)
    students: List["Students"] = Relationship(back_populates="stclass")
    classname: str
    schoolname: str
    teachername: str = ""
    scode: int=Field(default=None, unique=True, index=True)
    tcode: int=Field(default=None, unique=True, index=True)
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
    scode: int = 0
    tcode: int = 0
    newname: str =""
    @rx.event
    def set_schoolname(self, value: str):
        self.schoolname = value

    @rx.event
    def set_classname(self, value: str):
        self.classname = value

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
        classcode=randint(100000, 999999)
        teachcode=randint(100000, 999999)
        new_class = Classes(
            classname=self.classname,
            schoolname=self.schoolname,
            teachername=self.teachername,
            scode=classcode,
            tcode=teachcode
        )
        with rx.session() as session:
            session.add(new_class)
            session.commit()
            session.refresh(new_class)
            self.current_class_id = new_class.id
        self.scode = classcode
        self.tcode = teachcode
        return rx.redirect("/teachhome")

    @rx.event
    def load_class_code(self):
        if self.current_class_id > 0:
            with rx.session() as session:
                class_record = session.exec(
                    select(Classes).where(Classes.id == self.current_class_id)
                ).first()
            if class_record:
                self.scode = class_record.scode
                self.tcode = class_record.tcode
        elif self.teachername:
            with rx.session() as session:
                latest_class = session.exec(
                    select(Classes).where(Classes.teachername == self.teachername)
                ).first()
                if latest_class:
                    self.current_class_id = latest_class.id
                    self.scode = latest_class.scode
                    self.tcode = latest_class.tcode
    @rx.event
    def join_class(self, newname: str, st_code: str):
        try:
            code_int = int(st_code)
        except:
            return

        query = select(Classes).where(Classes.scode == code_int)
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
    @rx.event
    def teach_join_class(self, st_code: str):
        try:
            code_int = int(st_code)
        except:
            return

        query = select(Classes).where(Classes.tcode == code_int)
        with rx.session() as session:
            result = session.exec(query).first()
            if result:
                self.current_class_id = result.id
                return rx.redirect("/teachhome")
            else:
                return