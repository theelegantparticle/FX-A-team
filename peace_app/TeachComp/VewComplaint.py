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
    @rx.event
    def SetType(self, value):
        self.complaint_type= value
        self.submitted = False
    @rx.event
    def SetDisc(self, value):
        self.complaint_description = value
        self.submitted = False
    @rx.event
    def GiveComplaints(self):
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
    @rx.event
    def GetComplaints(self):

        with rx.session() as session:
            test=select(ComplaintTable).where(ComplaintTable.class_id == self.current_class_id)
            ex=session.exec(test).all()
            self.complaints=[{"type":row.complaint_type,
                              "disc":row.complaint_description
                              }
                              for row in ex
                              ]
def ViewComplaints():
    return rx.box(
        Teachsidebar(),
        rx.box(
            rx.table.root(
                rx.table.header(
                    rx.table.row(
                        rx.table.cell("Bullying type", color="#183D35", background_color="#F4F1E8", border="1px solid #183D35"),
                        rx.table.cell("Description", color="#183D35", background_color="#F4F1E8", border="1px solid #183D35")
                    ),
                ),
                rx.table.body(
                    rx.foreach(
                        Complaint.complaints,
                        lambda complaint: rx.table.row(
                            rx.table.cell(complaint["type"], color="#183D35", background_color="#F4F1E8", border="1px solid #183D35"),
                            rx.table.cell(complaint["disc"], color="#183D35", background_color="#F4F1E8", border="1px solid #183D35")
                        )
                    )
                ),
                background_color="#F4F1E8",
                color="#183D35",
                border="1px solid #183D35",
                border_collapse="collapse",
            ),
            margin_left="16em",
            width="calc(100% - 16em)",
            padding="2em",
            background_color="#D9D3C3",
        ),
        width="100%",
        min_height="100vh",
    )