import reflex as rx
from Settingvariables import*  
def selector():
    return rx.vstack(
        rx.text("Select your role:"),
        rx.hstack(
            rx.button("Teacher", on_click=Teach),
            rx.button("Student", on_click=Bud),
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
        rx.text("Class created successfully!")
    )
def Bud():
    return rx.vstack(
        rx.heading("Welcome mate! You can enter your class code here to join your classroom."),
        rx.input(placeholder="Enter code here...", on_change=TeacherAddClasses.set_st_code),
        rx.button("Join Class", on_click=lambda: TeacherAddClasses.join_class(TeacherAddClasses.st_code)),
    )
app=rx.App()
app.add_page(selector, route="/")