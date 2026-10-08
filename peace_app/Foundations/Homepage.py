import reflex as rx
from ..TeachComp.StudentView import ShowInfo
from ..TeachComp.DeadlineSet import Deadline, DeadlineUI
from ..StudentComp.MeditationGuide import meditation
from ..StudentComp.AIConc import chat
from ..TeachComp.VewComplaint import ViewComplaints
def sidebar_item(text, icon, href):
    return rx.link(
        rx.hstack(
            rx.image(src=icon,
                     width="30px",
                     height="30px"),
            rx.text(text),
            align="center",
            width="100%",
            padding="0.75rem",
            style={
                "_hover": {
                    "bg": "white",
                    "color": "black",
                },
                "border-radius": "0.5em",
            },
        ),
        href=href,
        underline="none",
        width="100%",
    )
def Budsidebar() -> rx.Component:
    return rx.box(
         rx.vstack(
        rx.hstack(
              rx.image(src="auxilarlogo.png"),
              rx.text("Auxilar"),
              align="center",
        ),
    sidebar_item("Home Page", "home.png", "/studhome"),
    sidebar_item("File a complaint", "bully.png", "/studgivecomp"),
    sidebar_item("View deadlines", "deadlines.png", "/studtabview"),
    sidebar_item("Meditate", "meditation.png", "/med"),
    sidebar_item("AI counsellor", "AI.png","/studAI"),
    spacing="1",
    width="16em",
         ),
    position="fixed",
    left="0px",
    top="0px",
    height="100vh",
    z_index="5",
    )
def Teachsidebar():
    return rx.box(
             rx.vstack(
            rx.hstack(
                  rx.image(src="auxilarlogo.png"),
                  rx.text("Auxilar", font_weight="bold"),
                  align="center",
            ),
        sidebar_item("Home Page", "home.png", "/teachhome"),
        sidebar_item("View complaints", "bully.png", "/teachseecomp"),
        sidebar_item("Set deadlines", "deadlines.png", "/teachdeadlines"),
        sidebar_item("Meditate", "meditation.png", "/med"),
        spacing="1",
        width="16em",
             ),
        position="fixed",
        left="0px",
        top="0px",
        height="100vh",
        z_index="5",
        )

