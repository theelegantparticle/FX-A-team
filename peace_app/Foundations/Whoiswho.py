import reflex as rx
from .Settingvariables import *


class WhoIsWhoState(rx.State):
    role: str = ""

    @rx.event
    def select_role(self, role: str):
        self.role = role


def selector():
    return rx.vstack(
        rx.text("Select your role:"),
        rx.hstack(
            rx.button("Teacher", on_click=WhoIsWhoState.select_role("teacher")),
            rx.button("Student", on_click=WhoIsWhoState.select_role("student")),
        ),
        rx.cond(
            WhoIsWhoState.role == "teacher",
            Teach(),
            rx.cond(
                WhoIsWhoState.role == "student",
                Bud(),
                rx.fragment(),
            ),
        ),
    )
def Teach():
    return rx.vstack(
        rx.heading("Welcome Teacher! You can create your classroom here."),
        rx.input(placeholder="Enter School name",
                 on_change=TeacherAddClasses.set_schoolname),
        rx.input(placeholder="Enter Class name eg: 11-B", 
                 on_change=TeacherAddClasses.set_classname),
        rx.button("Create Class", on_click=TeacherAddClasses.create_class),
        rx.cond(
            TeacherAddClasses.class_created,
            rx.text(f"Class created successfully! your join code is: {TeacherAddClasses.code}"),
            rx.fragment(),
        ),
    )
def Bud():
    return rx.vstack(
        rx.heading("Welcome mate! You can enter your join code here to join your classroom."),
        rx.input(placeholder="Enter your name", on_change=TeacherAddClasses.set_st_name),       
        rx.input(placeholder="Enter code here...", on_change=TeacherAddClasses.set_st_code),
        rx.button("Join Class", on_click=lambda: TeacherAddClasses.join_class(TeacherAddClasses.st_code)),
        rx.text(f"The class you joined is {TeacherAddClasses.j_classname} at {TeacherAddClasses.j_schoolname}"),
        rx.fragment())
app=rx.App()
app.add_page(selector, route="/")