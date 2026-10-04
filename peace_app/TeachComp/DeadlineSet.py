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
    @rx.event
    def ddate_set(self, value):
        self.deadline_date = value
    def d_set(self, value):
            self.deadline_date = value
    def dinfo_set(self, value):
            self.deadline_date = value
    def Givedeadline(self):
          new_deadline=DeadlinesRegister(deadline_date=self.deadline_date,
                                         deadline=self.deadline,
                                         deadline_info=self.deadline_info)
          with rx.session() as session:
                session.add(new_deadline)
                session.commit()