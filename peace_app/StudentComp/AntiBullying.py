import reflex as rx
from ..TeachComp.VewComplaint import Complaint
from ..Foundations.Homepage import Budsidebar
def GiveCompUI():
    return rx.box(
        Budsidebar(),
        rx.vstack(
        rx.heading("File a complaint to your Class Teacher", color="#183D35"),
        rx.input(
            placeholder="Complaint type",
            on_change=Complaint.SetType,
        ),
        rx.input(
            placeholder="Description",
            on_change=Complaint.SetDisc,
        ), 
        rx.button("Submit Complaint",
            on_click=Complaint.GiveComplaints,
            width="14em",
            padding="1em",
            ),
        rx.cond(
            Complaint.submitted,
            rx.text(
                "Your complaint has been submitted! Please relax. Your details are kept confidential",
                color="#183D35",
                role="status",
            ),
            rx.fragment(),
        ),
        justify="center",
        align="stretch",
        width="100%",
        padding="2em",
        color="#183D35",
        ),
        margin_left="16em",
        width="calc(100% - 16em)"
    )