import asyncio
import reflex as rx

class Meditation(rx.State):
    seconds: int = 3
    running: bool = False
    count:int =1
    @rx.event
    def start(self):
        if self.running:
            return
        self.seconds=3
        self.count=1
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

def meditation():
    return rx.vstack(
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
        rx.button("Start", on_click=Meditation.start, disabled=Meditation.running),
    )