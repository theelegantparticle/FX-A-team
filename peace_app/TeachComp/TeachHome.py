import reflex as rx
from ..Foundations.Homepage import Teachsidebar
from ..Foundations.Settingvariables import TeacherAddClasses
def TeachUI() -> rx.Component:
    return rx.box(
        Teachsidebar(),
        rx.center(
            rx.vstack(
                rx.text("Hello! how do you do?"),
                rx.text("\"The art of teaching is the art of assisting discovery\" "),
                rx.cond(
                    TeacherAddClasses.current_class_id > 0,
                    rx.text(f"Student join code: {TeacherAddClasses.scode}",
                            f"Your join code to log back in: {TeacherAddClasses.tcode}"),
                    rx.fragment(),
                ),
                align="center",
                spacing="4",
            ),
            margin_left="16em",
            width="calc(100% - 16em)",
            min_height="100vh",
            background_color="#393939",
        ),width="100%",
        min_height="100vh",
    )
