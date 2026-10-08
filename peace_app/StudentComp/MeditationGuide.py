import asyncio
import reflex as rx
from ..Foundations.Homepage import Budsidebar, Teachsidebar

class Meditation(rx.State):
    seconds: int = 3
    running: bool = False
    count:int =1
    has_started: bool = False

    @rx.event
    def start(self):
        if self.running:
            return
        self.seconds=3
        self.count=1
        self.has_started = True
        self.running = True
        return Meditation.tick

    @rx.event(background=True)
    async def tick(self):
        while True:
            await asyncio.sleep(1)
            async with self:
                if not self.running:
                    return
                if self.seconds > 1:
                    self.seconds -= 1
                elif self.count < 3:
                    self.count += 1
                    self.seconds = 3
                else:
                    self.seconds = 0
                    self.running = False
                    return

def _meditation_page(sidebar: rx.Component) -> rx.Component:
    return rx.box(
        sidebar,
        rx.center(
            rx.vstack(
                rx.cond(
                    Meditation.has_started,
                    rx.vstack(
                        rx.heading("Try the 3x3 breathing exercise"),
                        rx.cond(
                            Meditation.count == 1,
                            rx.text("INHALE SLOWLY"),
                            rx.cond(
                                Meditation.count == 2,
                                rx.text("HOLD"),
                                rx.cond(
                                    Meditation.seconds > 0,
                                    rx.text("EXHALE SLOWLY"),
                                    rx.text("MEDITATION OVER"),
                                ),
                            ),
                        ),
                        rx.text(Meditation.seconds),
                        align="center",
                        spacing="4",
                    ),
                    rx.fragment(),
                ),
                rx.button(
                    "3x3 Breathing",
                    on_click=Meditation.start,
                    disabled=Meditation.running,
                ),
                rx.button("Box Breathing"),
                rx.button("Body Scan"),
                rx.button("Grounding"),
                rx.button("Mindful Pause"),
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