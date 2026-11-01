import reflex as rx
from ..Foundations.Settingvariables import TeacherAddClasses

def JoinClassPage() -> rx.Component:
    return rx.center(
        rx.image(
            src=rx.asset("auxilarlogo.png"),
            alt="Logo",
            position="absolute",
            top="20px",
            left="20px",
            width="100px",
        ),
        rx.box(
            rx.vstack(
                rx.heading("Join Class", size="7", color="#D9D3C3"),
                rx.text("Enter your details to join the class", color="#D9D3C3"),
                rx.vstack(
                    rx.input(
                        placeholder="Enter class code",
                        on_change=TeacherAddClasses.set_st_code,
                    ),
                    rx.button(
                        "Join Class",
                        on_click=TeacherAddClasses.teach_join_class(
                            TeacherAddClasses.st_code
                        ),
                    ),
                ),
            ),
            background_color="#183D35",
            padding="50px",
            border_radius="30px",
        ),
        width="100%",
        min_height="100vh",
        background_color="#D9D3C3",
    )
