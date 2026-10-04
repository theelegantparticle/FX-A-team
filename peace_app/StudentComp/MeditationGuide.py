import reflex as rx

class Meditation(rx.State):
    seconds: int = 3
    running: bool = False
    count:int =1
    @rx.event
    def start(self):
        self.running = True
    @rx.event
    def tick(self):
        if self.running:
            if self.seconds > 0:
                self.seconds -= 1
            elif self.count<3 and self.seconds==0:
                self.seconds=3 
                self.count+=1
            else:
                self.running=False
def meditation():
            return(rx.cond (Meditation.count ==1,
                    rx.vstack(
                    rx.Heading("Try the 3x3 breathing exercise"),
                    rx.text("INHALE SLOWLY"),
                    rx.button("Start", on_click=Meditation.start),
                    rx.interval(
                            interval=1000,
                            on_tick=Meditation.tick
                            ),
                        rx.cond(Meditation.count ==2,
                                rx.text("HOLD"),
                                rx.text(Meditation.seconds),
                                rx.cond(Meditation.count==3,
                                                    rx.text("EXHALE SLOWLY"),
                                                    rx.text(Meditation.seconds),
                                                    rx.text("MEDITATION OVER"))
                )
            )
        )
    )