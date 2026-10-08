import reflex as rx
from ..TeachComp.StudentView import ShowInfo
from ..TeachComp.DeadlineSet import Deadline, DeadlineUI
from ..StudentComp.MeditationGuide import meditation
from ..StudentComp.AIConc import chat
from ..TeachComp.VewComplaint import ViewComplaints
def BudUI():
    return rx.box(
        rx.box(
        rx.vstack(
                rx.hstack(
                    rx.image(src=rx.asset("auxilarlogo.png"),
                            width="30px",
                            height="30px"),
                    rx.text("Auxilar"),
        ),
            rx.button(rx.image(src=rx.asset("bully.png"),
                            height="30px",
                            width="30px"),
                            rx.text("File a complaint"),
                            background_color="#272727",
                            on_click=rx.redirect("/studgivecomp")
                            ),
            rx.button(rx.text("View deadlines"), on_click=rx.redirect("/studtabview")),
            rx.button(rx.text("Talk to an AI counsellor"), on_click=rx.redirect("/studAI")),
            rx.button(rx.text("Meditate here"), on_click=rx.redirect("/med")),
                ),spacing="5"
    ),height="100vh",
    width="100vh",
    background_color="#272727"
    )
def TeachUI():
    return rx.vstack(
        rx.button("View complaints", on_click=rx.redirect("/teachseecomp")),
        rx.button("Set deadlines", on_click=rx.redirect("/teachdeadlines")),
        rx.button("See student's info", on_click=rx.redirect("/teachshowinfo")),
        rx.button("Meditate here", on_click=rx.redirect("/med")),
   )