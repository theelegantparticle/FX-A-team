import reflex as rx
from ..TeachComp.VewComplaint import Complaint
from ..Foundations.Homepage import Budsidebar
def GiveCompUI():
    return rx.box(
        Budsidebar(),
        rx.center(
        rx.vstack(
        rx.heading("File a complaint to your Class Teacher"),
        rx.input(
            placeholder="Complaint type",
            on_change=Complaint.SetType,
        ),
        rx.input(
            placeholder="Description",
            on_change=Complaint.SetDisc,
        ),
        rx.button("Submit Complaint",
            on_click=Complaint.GiveComplaints
            ),
        rx.cond(
            Complaint.submitted,
            rx.text(
                "Your complaint has been submitted! Please relax. Your details are kept confidential",
                color="green",
                role="status",
            ),
            rx.fragment(),
        ),
        rx.cond(
            Complaint.submission_error != "",
            rx.text(Complaint.submission_error, color="red", role="alert"),
            rx.fragment(),
        ),
        )
    )
    )