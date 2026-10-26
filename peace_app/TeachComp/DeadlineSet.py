import reflex as rx
from sqlmodel import select, Field, SQLModel
from ..Foundations.Homepage import Teachsidebar
class DeadlinesRegister(SQLModel, table=True):
    id:int = Field(default =None, primary_key=True)
    deadline_date:str
    deadline:str
    deadline_info:str
class Deadline(rx.State):
    deadline_date:str = ""
    deadline: str =""
    deadline_info:str =""
    deadline_list:list[dict[str,str]]=[]
    @rx.event
    def ddate_set(self, value):
        self.deadline_date = value
    @rx.event
    def d_set(self, value):
        self.deadline = value
    @rx.event
    def dinfo_set(self, value):
        self.deadline_info = value
    @rx.event
    def GiveDeadline(self):
          new_deadline=DeadlinesRegister(deadline_date=self.deadline_date,
                                         deadline=self.deadline,
                                         deadline_info=self.deadline_info)
          with rx.session() as session: 
                session.add(new_deadline)
                session.commit()
    @rx.event
    def SeeDeadline(self):
          with rx.session() as session:
               test=select(DeadlinesRegister)
               ex=session.exec(test).all()
               self.deadline_list=[{"date":row.deadline_date,
                                   "deadline":row.deadline,
                                   "info":row.deadline_info}for row in ex]
def DeadlineUI():
    return rx.box(
         Teachsidebar(),
         rx.vstack(
    rx.input(placeholder="Enter the date of the deadline", on_change= Deadline.ddate_set),
    rx.input(placeholder="Enter the deadline", on_change= Deadline.d_set),
    rx.input(placeholder="Enter extra information on the deadline", on_change =Deadline.dinfo_set),
    rx.button("publish", on_click=Deadline.GiveDeadline),
    rx.button("See current deadlines", on_click=rx.redirect("/teachseetab"),),
            margin_left="16em",
            width="calc(100% - 16em)",
            min_height="100vh",
            padding="2em",
        ),
        width="100%",
        min_height="100vh",
    )
def TeachTableView():
    return rx.box(
        Teachsidebar(),
        rx.box(
            rx.table.root(
            rx.table.header(
                rx.table.row(
                    rx.table.cell("date"),
                    rx.table.cell("deadline"),
                    rx.table.cell("additional information")
                )
            ),
            rx.table.body(rx.foreach(
                Deadline.deadline_list,
                lambda dln:rx.table.row(
                    rx.table.cell(dln["date"]),
                    rx.table.cell(dln["deadline"]),
                    rx.table.cell(dln["info"])
                )

            ))

            ),
            rx.button("remove deadline"),
            margin_left="16em",
            width="calc(100% - 16em)",
            min_height="100vh",
            padding="2em",
        ),
        width="100%",
        min_height="100vh",
    )