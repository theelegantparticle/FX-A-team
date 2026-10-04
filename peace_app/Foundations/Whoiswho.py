import reflex as rx
from .Settingvariables import *
from Homepage import TeachUI, BudUI
def selector():
    return rx.vstack(
        rx.text("Select your role:"),
        rx.hstack(
            rx.button("Teacher", on_click=rx.redirect("/teach")),
            rx.button("Student", on_click=rx.redirect("/student")),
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
            rx.button("See features", on_click=rx.redirect("/teachfeats")),
            rx.fragment(),
        ),
    )
def Bud():
    return rx.vstack(
        rx.heading("Welcome mate! You can enter your join code here to join your classroom."),
        rx.input(placeholder="Enter your name", on_change=TeacherAddClasses.set_st_name),       
        rx.input(placeholder="Enter code here...", on_change=TeacherAddClasses.set_st_code),
        rx.button("Join Class", on_click=lambda: TeacherAddClasses.join_class(TeacherAddClasses.newname, TeacherAddClasses.st_code)),
        rx.button("See features", on_click=rx.redirect("/studfeats")),
        rx.fragment()
        )
app=rx.App()
app.add_page(selector, route="/")
app.add_page(Teach, route="/teach")
app.add_page(Bud, route="/student")
app.add_page(BudUI, route="/studfeats")
app.add_page(TeachUI, route="/teachfeats")