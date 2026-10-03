import reflex as rx
from ..TeachComp.StudentView import GetStud, ShowInfo
from .Whoiswho import WhoIsWhoState

def BudUI():
    return rx.hstack(
        rx.button("File a complaint"),
        rx.button("View deadlines"),
        rx.button("Talk to an AI counsellor"),
        rx.button("Meditate here")
    )
def TeachUI():
    return rx.hstack(
        rx.button("View complaints"),
        rx.button("Set deadlines"),
        rx.button("See student's info", on_click=GetStud.load_buds),
        rx.button("Meditate here"),
        ShowInfo()
    )
def SelectUI():
    return rx.cond(
        WhoIsWhoState.role == "teacher",
        TeachUI(),
        rx.cond(
            WhoIsWhoState.role == "student",
            BudUI(),
            rx.text("Invalid input"),
        )
    )
