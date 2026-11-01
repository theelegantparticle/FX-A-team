import reflex as rx
from ..Foundations.Homepage import Budsidebar, Teachsidebar

class Meditation(rx.State):
    selected_technique: str = ""
    @rx.event
    def show_box_breathing(self):
        self.selected_technique = "box"
    @rx.event
    def show_5x5(self):
        self.selected_technique = "five_by_five"
    @rx.event
    def show_478(self):
        self.selected_technique = "four_seven_eight"
    @rx.event
    def show_triangle_breathing(self):
        self.selected_technique = "triangle"
        
def _meditation_page(sidebar: rx.Component) -> rx.Component:
    return rx.box(
        sidebar,
        rx.center(
            rx.vstack(
                rx.cond(
                    Meditation.selected_technique == "box",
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
                rx.cond(
                    Meditation.selected_technique == "five_by_five",
                    rx.box(
                        rx.video(
                            src="/med55.mp4",
                            controls=True,
                            width="100%",
                        ),
                        width="100%",
                        max_width="720px",
                    ),
                    rx.fragment(),
                ),
                rx.cond(
                    Meditation.selected_technique == "four_seven_eight",
                    rx.box(
                        rx.video(
                            src="/m478.mp4",
                            controls=True,
                            width="100%",
                        ),
                        width="100%",
                        max_width="720px",
                    ),
                    rx.fragment(),
                ),
                rx.cond(
                    Meditation.selected_technique == "triangle",
                    rx.box(
                        rx.video(
                            src="/medtriangle.mp4",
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
                    cursor="pointer",
                    on_click=Meditation.show_box_breathing,),
                rx.button("5-5 breathing",
                          cursor="pointer",
                          on_click=Meditation.show_5x5,),
                rx.button("4-7-8 Technique",
                          cursor="pointer",
                          on_click=Meditation.show_478,),
                rx.button("Triangle Breathing",
                          cursor="pointer",
                          on_click=Meditation.show_triangle_breathing),
                align="center",
                spacing="4",
            ),
            margin_left="16em",
            width="calc(100% - 16em)",
            min_height="100vh",
            background_color="#D9D3C3",
            color="#183D35",
        ),
        width="100%",
        min_height="100vh",
    )


def meditation():
    return _meditation_page(Budsidebar())


def teacher_meditation():
    return _meditation_page(Teachsidebar())