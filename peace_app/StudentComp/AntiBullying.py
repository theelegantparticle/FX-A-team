import reflex as rx
from ..TeachComp.VewComplaint import Complaint
class Sendcomp(rx.State):
    @rx.event
    def GiveCompUI():
        return rx.vstack(
            rx.heading("File a complaint to your Class Teacher"),
            rx.input("complaint type",
                     on_change=Complaint.SetType),
            rx.input("Description", 
                     on_change=Complaint.SetDisc),
            rx.button("Submit Compliant",
                      on_click=lambda: Complaint.GiveComplaints(Complaint.complaint_type, Complaint.complaint_description))
        )