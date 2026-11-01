import reflex as rx
from sqlmodel import select, Field, SQLModel
from typing import Any
from ..Foundations.Homepage import Teachsidebar
from ..Foundations.Settingvariables import UserSession

class DeadlinesRegister(SQLModel, table=True):
    id:int = Field(default =None, primary_key=True)
    deadline_date:str
    deadline:str
    deadline_info:str
    class_id: int = Field(foreign_key="classes.id")

class Deadline(UserSession):
    deadline_date:str = ""
    deadline: str =""
    deadline_info:str =""
    deadline_list:list[dict[str, Any]]=[]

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
                                       deadline_info=self.deadline_info,
                                       class_id=self.current_class_id)
        with rx.session() as session:
            session.add(new_deadline)
            session.commit()

    @rx.event
    def remove_deadline(self, deadline_id: int):
        with rx.session() as session:
            record = session.exec(
                select(DeadlinesRegister).where(
                    DeadlinesRegister.id == deadline_id,
                    DeadlinesRegister.class_id == self.current_class_id,
                )
            ).first()
            if record:
                session.delete(record)
                session.commit()
        return self.SeeDeadline()

    @rx.event
    def SeeDeadline(self):
          with rx.session() as session:
               test=select(DeadlinesRegister).where(DeadlinesRegister.class_id == self.current_class_id)
               ex=session.exec(test).all()
               self.deadline_list=[{"id":row.id, "date":row.deadline_date,
                                   "deadline":row.deadline,
                                   "info":row.deadline_info}for row in ex]

def DeadlineUI():
    return rx.box(
         Teachsidebar(),
         rx.center(
            rx.vstack(
                rx.heading("Enter the upcoming deadlines here!", align="center"),
                rx.input(placeholder="Enter the date of the deadline", on_change=Deadline.ddate_set),
                rx.input(placeholder="Enter the deadline", on_change=Deadline.d_set),
                rx.input(placeholder="Enter extra information on the deadline", on_change=Deadline.dinfo_set),
                rx.button("publish", on_click=Deadline.GiveDeadline),
                rx.button("See current deadlines", on_click=rx.redirect("/teachseetab")),
                width="100%",
                max_width="42rem",
                align="stretch",
                spacing="4",
            ),
            margin_left="16em",
            width="calc(100% - 16em)",
            min_height="100vh",
            padding="2em",
        ),
    ),


def TeachTableView():
    return rx.box(
        Teachsidebar(),
        rx.box(
            rx.table.root(
                rx.table.header(
                    rx.table.row(
                        rx.table.cell("date", color="#183D35", background_color="#F4F1E8", border="1px solid #183D35"),
                        rx.table.cell("deadline", color="#183D35", background_color="#F4F1E8", border="1px solid #183D35"),
                        rx.table.cell("additional information", color="#183D35", background_color="#F4F1E8", border="1px solid #183D35"),
                        rx.table.cell("action", color="#183D35", background_color="#F4F1E8", border="1px solid #183D35")
                    )
                ),
                rx.table.body(rx.foreach(
                    Deadline.deadline_list,
                    lambda dln:rx.table.row(
                        rx.table.cell(dln["date"], color="#183D35", background_color="#F4F1E8", border="1px solid #183D35"),
                        rx.table.cell(dln["deadline"], color="#183D35", background_color="#F4F1E8", border="1px solid #183D35"),
                        rx.table.cell(dln["info"], color="#183D35", background_color="#F4F1E8", border="1px solid #183D35"),
                        rx.table.cell(
                            rx.button(
                                "Delete",
                                on_click=lambda: Deadline.remove_deadline(dln["id"]),
                                size="1"
                            ),
                            color="#183D35",
                            background_color="#F4F1E8",
                            border="1px solid #183D35",
                        )
                    )
                )),
                background_color="#F4F1E8",
                color="#183D35",
                border_collapse="collapse",
                border="1px solid #183D35",
            ),
            margin_left="16em",
            width="calc(100% - 16em)",
            min_height="100vh",
            padding="2em",
            background_color="#D9D3C3",
        ),
        width="100%",
        min_height="100vh",
    )
