import reflex as rx
class HomePageState(rx.State):
    @rx.event
    def BudUI():
        return rx.hstack(
            rx.button("File a complaint"),
            rx.button("View deadlines"),
            rx.button("Talk to an AI counsellor"),
            rx.button("Meditate here"))