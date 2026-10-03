import reflex as rx
from ..Foundations.Settingvariables import Students
from sqlmodel import select 
class GetStud(rx.State):
    bud_names:list[str]=[]
    @rx.event
    def load_buds(self):
        with rx.session() as session:
            extract=session.exec(select(Students)).all()
            self.bud_names=[student.studentname for student in extract]
def ShowInfo():
    return rx.foreach(GetStud.bud_names, lambda name: rx.text(name))
