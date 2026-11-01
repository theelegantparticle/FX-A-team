import reflex as rx
from ..Foundations.Homepage import Teachsidebar
from ..Foundations.Settingvariables import TeacherAddClasses


def TeachUI() -> rx.Component:
    return rx.box(
        Teachsidebar(),
        rx.box(
            rx.center(
                rx.box(
                    rx.vstack(
                        rx.heading("\"The art of teaching is the art of assisting discovery\" ",
                            color="#D9D3C3",
                        ),
                        rx.text(f"Welcome to your class, {TeacherAddClasses.teachername}!",
                            color="#D9D3C3",
                        ),
                        rx.text(f"Your class code is: {TeacherAddClasses.scode}",
                            color="#D9D3C3",
                        ),
                        rx.text(f"Your code is: {TeacherAddClasses.tcode}",
                            color="#D9D3C3",
                        ),
                        rx.text("Remember this code to access your class and teacher account",
                            weight="bold",
                            color="#D9D3C3",
                        ),align="center",
                        spacing="4",
                    ),background="#183D35",
                    padding="2em",
                    border_radius="20px",
                ),width="100%",
                min_height="100vh",
            ),margin_left="16em",
            width="calc(100% - 16em)",
            min_height="100vh",
            background="#D9D3C3",
        ),
    )
