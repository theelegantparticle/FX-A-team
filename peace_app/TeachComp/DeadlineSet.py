import reflex as rx
from sqlmodel import select, Field, SQLModel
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
          with rx.session as session:
               ex=session.exec(select(DeadlinesRegister)).all()
               self.deadline_list=[{"date":row.deadline_date,
                                   "deadline":row.deadline,
                                   "info":row.deadline_info}for row in ex]
    def DeadlineUI(self):
         rx.text(placeholder="Enter the date of the deadline", on_change=lambda: self.ddate_set)
               