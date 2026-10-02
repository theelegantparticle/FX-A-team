import reflex as rx
from Settingvariables import*  
def selector():
    return rx.vstack(
        rx.text("Select your role:"),
        rx.hstack(
            rx.button("Teacher"),
            rx.button("Student"),
        ),
    )
def Teach():
    return rx.vstack(
        rx.heading("Welcome Teacher! You can create your classroom here."),
        rx.input(placeholder="Enter School name",
                 on_change=HomePage.set_schoolname),
        rx.input(placeholder="Enter Class name eg: 11-B", 
                 on_change=HomePage.set_classname),
        rx.button("Create Class", on_click=TeacherAddClasses.create_class),
        rx.text("Class created successfully!")
    )
app=rx.App()
app.add_page(selector, route="/")