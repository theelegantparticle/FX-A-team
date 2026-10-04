import reflex as rx
from ..TeachComp.StudentView import GetStud, ShowInfo
from Whoiswho import app
from ..StudentComp.AntiBullying import Sendcomp
from ..StudentComp.DeadlineView import View
def BudUI():
    return rx.hstack(
        rx.button("File a complaint", on_click=rx.redirect("/studgivecomp")),
        rx.button("View deadlines", on_click=rx.redirect("/studtabview")),
        rx.button("Talk to an AI counsellor"),
        rx.button("Meditate here")
    )
def TeachUI():
    return rx.hstack(
        rx.button("View complaints"),
        rx.button("Set deadlines"),
        rx.button("See student's info", on_click=rx.redirect("/teachshowinfo")),
        rx.button("Meditate here"),
   )
app.add_page(ShowInfo, route="/teachshowinfo")
app.add_page(Sendcomp.GiveCompUI, route ="/studgivecomp")
app.add_page(View.TableView, route="/studtabview")