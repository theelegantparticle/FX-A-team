import reflex as rx
from ..Foundations.Homepage import Budsidebar
def BudUI() -> rx.Component:
    return rx.box(
        Budsidebar(),
        rx.center(
            rx.vstack(
                rx.text("Hello! how do you do?"),
                rx.text("\"No act of kindness, no matter how small, is ever wasted.\" "),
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

