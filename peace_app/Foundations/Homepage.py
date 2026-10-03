import reflex as rx
from ..TeachComp.StudentView import ShowInfo, load_buds
from .Whoiswho import WhoIsWhoState
class HomePageState(rx.State):
    @rx.event
    def BudUI():
        return rx.hstack(
            rx.button("File a complaint"),
            rx.button("View deadlines"),
            rx.button("Talk to an AI counsellor"),
            rx.button("Meditate here"))
    @rx.event
    def TeachUI():
        return rx.hstack(
            rx.button("View complaints"),
            rx.button("Set deadlines"),
            rx.button("See student's info", on_click=load_buds),
            rx.button("Meditate here"),
            ShowInfo()
        )
    def SelectUI():
        rx.cond(WhoIsWhoState.role =="Teacher",
                TeachUI(),
                WhoIsWhoState.role=="Student",
                BudUI())