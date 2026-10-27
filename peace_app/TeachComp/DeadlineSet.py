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
    deadline_error: str = ""
    class_error: str = ""

    @rx.event
    def ddate_set(self, value):
        self.deadline_date = value
        self.deadline_error = ""

    @rx.event
    def d_set(self, value):
        self.deadline = value
        self.deadline_error = ""

    @rx.event
    def dinfo_set(self, value):
        self.deadline_info = value
        self.deadline_error = ""

    @rx.event
    def GiveDeadline(self):
        if self.current_class_id <= 0:
            self.deadline_error = "Create a class before publishing a deadline."
            return

        new_deadline=DeadlinesRegister(deadline_date=self.deadline_date,
                                       deadline=self.deadline,
                                       deadline_info=self.deadline_info,
                                       class_id=self.current_class_id)
        with rx.session() as session:
            session.add(new_deadline)
            session.commit()
        self.deadline_error = ""

    @rx.event
    def remove_deadline(self, deadline_id: int):
        if self.current_class_id <= 0:
            self.deadline_error = "No class is selected. Create or join a class first."
            return self.SeeDeadline()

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
                self.deadline_error = ""
            else:
                self.deadline_error = "That deadline does not belong to the selected class."
        return self.SeeDeadline()

    @rx.event
    def SeeDeadline(self):
          if self.current_class_id <= 0:
               self.deadline_list = []
               self.class_error = "No class is selected. Create or join a class first."
               return

          with rx.session() as session:
               test=select(DeadlinesRegister).where(DeadlinesRegister.class_id == self.current_class_id)
               ex=session.exec(test).all()
               self.deadline_list=[{"id":row.id, "date":row.deadline_date,
                                   "deadline":row.deadline,
                                   "info":row.deadline_info}for row in ex]
          self.class_error = ""

def DeadlineUI():
    return rx.box(
         Teachsidebar(),
         rx.vstack(
            rx.input(placeholder="Enter the date of the deadline", on_change= Deadline.ddate_set),
            rx.input(placeholder="Enter the deadline", on_change= Deadline.d_set),
            rx.input(placeholder="Enter extra information on the deadline", on_change =Deadline.dinfo_set),
            rx.button("publish", on_click=Deadline.GiveDeadline),
            rx.cond(
                Deadline.deadline_error != "",
                rx.text(Deadline.deadline_error, role="alert"),
                rx.fragment(),
            ),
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
                        rx.table.cell("additional information"),
                        rx.table.cell("action")
                    )
                ),
                rx.table.body(rx.foreach(
                    Deadline.deadline_list,
                    lambda dln:rx.table.row(
                        rx.table.cell(dln["date"]),
                        rx.table.cell(dln["deadline"]),
                        rx.table.cell(dln["info"]),
                        rx.table.cell(
                            rx.button(
                                "Delete",
                                on_click=lambda: Deadline.remove_deadline(dln["id"]),
                                color_scheme="red",
                                size="1"
                            )
                        )
                    )
                ))
            ),
            rx.cond(
                Deadline.deadline_error != "",
                rx.text(Deadline.deadline_error, role="alert"),
                rx.fragment(),
            ),
            rx.cond(
                Deadline.class_error != "",
                rx.text(Deadline.class_error, role="alert"),
                rx.fragment(),
            ),
            margin_left="16em",
            width="calc(100% - 16em)",
            min_height="100vh",
            padding="2em",
        ),
        width="100%",
        min_height="100vh",
    )
