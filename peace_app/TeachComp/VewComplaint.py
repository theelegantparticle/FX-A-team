import reflex as rx
from sqlmodel import select, SQLModel, Field
class ComplaintTable(SQLModel, table=True):
    id: int = Field(default=None, primary_key=True)
    complaint_type: str
    complaint_description: str
class Complaint(rx.State):
    def GiveComplaints(self, complaint_type: str, complaint_description: str):
        with rx.session() as session:
            new_complaint=ComplaintTable(complaint_type =complaint_type, complaint_description=complaint_description)
            session.add(new_complaint)
            session.commit()
    def GetComplaints(self):
        result=select(ComplaintTable).all()
        with rx.session as session:
            ex=exec(result)
def ViewComplaints():
    rx.table.root(
        rx.table.header(
            rx.table.row(
                rx.table.cell("Bullying type"),
                rx.table.cell("Description")
        )
    ),
    rx.table.body(
        rx.ta
    )
    )


