import reflex as rx
from ..Foundations.Homepage import Budsidebar, Teachsidebar

class Meditation(rx.State):
    box_breathing_selected: bool = False

    @rx.event
    def show_box_breathing(self):
        self.box_breathing_selected = True

def _meditation_page(sidebar: rx.Component) -> rx.Component:
    return rx.box(
        sidebar,
        rx.center(
            rx.vstack(
                rx.cond(
                    Meditation.box_breathing_selected,
                    rx.box(
                        rx.video(
                            src="/Medd.mp4",
                            controls=True,
                            width="100%",
                        ),
                        width="100%",
                        max_width="720px",
                    ),
                    rx.fragment(),
                ),
                rx.button(
                    "Box Breathing",
                    on_click=Meditation.show_box_breathing,
                ),
                rx.button("Body Scan",
                          cursor="pointer"),
                rx.button("Grounding",
                          cursor="pointer"),
                rx.button("Mindful Pause",
                          cursor="pointer"),
                align="center",
                spacing="4",
            ),
            margin_left="16em",
            width="calc(100% - 16em)",
            min_height="100vh",
            background_color="#393939",
            color="white",
        ),
        width="100%",
        min_height="100vh",
    )


def meditation():
    return _meditation_page(Budsidebar())


def teacher_meditation():
    return _meditation_page(Teachsidebar())