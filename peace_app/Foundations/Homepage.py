import reflex as rx
from ..TeachComp.StudentView import ShowInfo
from ..TeachComp.DeadlineSet import Deadline, DeadlineUI
from Whoiswho import app
from ..StudentComp.AntiBullying import Sendcomp
from ..StudentComp.DeadlineView import View
from ..StudentComp.MeditationGuide import Meditation
from ..StudentComp.AIConc import chat
from ..TeachComp.VewComplaint import ViewComplaints
def BudUI():
    return rx.hstack(
        rx.button("File a complaint", on_click=rx.redirect("/studgivecomp")),
        rx.button("View deadlines", on_click=rx.redirect("/studtabview")),
        rx.button("Talk to an AI counsellor", on_click=rx.redirect("/studAI")),
        rx.button("Meditate here", on_click=rx.redirect("/med"))
    )
def TeachUI():
    return rx.hstack(
        rx.button("View complaints", route=rx.redirect("/teachseecomp")),
        rx.button("Set deadlines"),
        rx.button("See student's info", on_click=rx.redirect("/teachshowinfo")),
        rx.button("Meditate here", on_click=rx.redirect("/med")),
   )
app.add_page(Sendcomp.GiveCompUI, route ="/studgivecomp")
app.add_page(View.TableView, route="/studtabview")
app.add_page(chat, route="/studAI")
app.add_page(Meditation, route="/med")
app.add_page(ViewComplaints, route="/teachseecomp")
app.add_page(ShowInfo, route="/teachshowinfo")
app.add_page(DeadlineUI, route="/teachdeadlines")
app.add_page(
    View.TableView,
    route="/studtabview",
    on_load=Deadline.SeeDeadline,
)