import reflex as rx
from ..TeachComp.VewComplaint import Complaint
def GiveCompUI():
    return rx.vstack(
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
            on_click=Complaint.GiveComplaints,
        ),
    )