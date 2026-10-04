import reflex as rx
from sqlmodel import select, SQLModel, Field
from ..TeachComp.VewComplaint import ComplaintTable, Complaint
class Sendcomp(rx.State):
    @rx.event
    def GiveCompUI():
        return rx.vstack(
            rx.heading("File a complaint to your Class Teacher"),
            rx.input("complaint type",
                     on_change=lambda:
            ) 
        )