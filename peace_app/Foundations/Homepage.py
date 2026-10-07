import reflex as rx
from ..TeachComp.StudentView import ShowInfo
from ..TeachComp.DeadlineSet import Deadline, DeadlineUI
from ..StudentComp.MeditationGuide import meditation
from ..StudentComp.AIConc import chat
from ..TeachComp.VewComplaint import ViewComplaints
def BudUI():
    return rx.vstack(
        rx.button("File a complaint", on_click=rx.redirect("/studgivecomp")),
        rx.button("View deadlines", on_click=rx.redirect("/studtabview")),
        rx.button("Talk to an AI counsellor", on_click=rx.redirect("/studAI")),
        rx.button("Meditate here", on_click=rx.redirect("/med")
                  )
    )
def TeachUI():
    return rx.vstack(
        rx.button("View complaints", on_click=rx.redirect("/teachseecomp")),
        rx.button("Set deadlines", on_click=rx.redirect("/teachdeadlines")),
        rx.button("See student's info", on_click=rx.redirect("/teachshowinfo")),
        rx.button("Meditate here", on_click=rx.redirect("/med")),
   )