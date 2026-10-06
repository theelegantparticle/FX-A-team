import reflex as rx
from ..Foundations.Settingvariables import *
from sqlmodel import select, SQLModel, Field
class ComplaintTable(SQLModel, table=True):
    id: int = Field(default=None, primary_key=True)
    complaint_type: str
    complaint_description: str
    
class Complaint(rx.State):
    complaint_type: str=""
    complaint_description: str=""
    complaints:list[dict[str,str]] = []
    @rx.event
    def SetType(self, value):
        self.complaint_type= value
    @rx.event
    def SetDisc(self, value):
        self.complaint_description = value
    @rx.event
    def GiveComplaints(self):
        with rx.session() as session:
            new_complaint=ComplaintTable(
                complaint_type=self.complaint_type,
                complaint_description=self.complaint_description,
            )
            session.add(new_complaint)
            session.commit()
        self.complaint_type = ""
        self.complaint_description = ""
    @rx.event
    def GetComplaints(self):
        with rx.session() as session:
            test=select(ComplaintTable).where(TeacherAddClasses.st_code==self.code)
            ex=session.exec(test).all()
            self.complaints=[{"type":row.complaint_type,
                              "disc":row.complaint_description
                              }
                              for row in ex
                              ]
def ViewComplaints():
    return(rx.table.root(
        rx.table.header(
            rx.table.row(
                rx.table.cell("Bullying type"),
                rx.table.cell("Description")
            ),
        ),
        rx.table.body(
            rx.foreach(Complaint.complaints,
                       lambda complaint: rx.table.row(
                           rx.table.cell(complaint["type"]), rx.table.cell(complaint["disc"])
                       ))

        ))
    )