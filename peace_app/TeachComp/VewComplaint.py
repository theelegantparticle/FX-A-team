import reflex as rx
from ..Foundations.Settingvariables import UserSession
from ..Foundations.Homepage import Teachsidebar
from sqlmodel import select, SQLModel, Field

class ComplaintTable(SQLModel, table=True):
    id: int = Field(default=None, primary_key=True)
    complaint_type: str
    complaint_description: str
    class_id: int = Field(foreign_key="classes.id")

class Complaint(UserSession):
    complaint_type: str=""
    complaint_description: str=""
    complaints:list[dict[str,str]] = []
    submitted: bool = False
    submission_error: str = ""
    class_error: str = ""

    @rx.event
    def SetType(self, value):
        self.complaint_type= value
        self.submitted = False
        self.submission_error = ""

    @rx.event
    def SetDisc(self, value):
        self.complaint_description = value
        self.submitted = False
        self.submission_error = ""

    @rx.event
    def GiveComplaints(self):
        if self.current_class_id <= 0:
            self.submission_error = "Join a class before submitting a complaint."
            return

        with rx.session() as session:
            new_complaint=ComplaintTable(
                complaint_type=self.complaint_type,
                complaint_description=self.complaint_description,
                class_id=self.current_class_id,
            )
            session.add(new_complaint)
            session.commit()
        self.complaint_type = ""
        self.complaint_description = ""
        self.submitted = True
        self.submission_error = ""

    @rx.event
    def GetComplaints(self):
        if self.current_class_id <= 0:
            self.complaints = []
            self.class_error = "No class is selected. Create or join a class first."
            return

        with rx.session() as session:
            test=select(ComplaintTable).where(ComplaintTable.class_id == self.current_class_id)
            ex=session.exec(test).all()
            self.complaints=[{"type":row.complaint_type,
                              "disc":row.complaint_description
                              }
                              for row in ex
                              ]
        self.class_error = ""

def ViewComplaints():
    return rx.box(
        Teachsidebar(),
        rx.box(
        rx.table.root(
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
        )),
        rx.cond(
            Complaint.class_error != "",
            rx.text(Complaint.class_error, role="alert"),
            rx.fragment(),
        ),
        margin_left="16em",
        width="calc(100% - 16em)",
        padding="2em",
        ),
        width="100%",
        min_height="100vh",
    )
