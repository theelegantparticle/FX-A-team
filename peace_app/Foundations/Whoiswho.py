import reflex as rx
from .Settingvariables import *
from ..StudentComp.AntiBullying import GiveCompUI
from .Homepage import TeachUI, BudUI
from ..TeachComp.DeadlineSet import Deadline, DeadlineUI
from ..TeachComp.StudentView import GetStud, ShowInfo
from ..TeachComp.VewComplaint import Complaint, ViewComplaints
from ..StudentComp.DeadlineView import TableView
from ..StudentComp.MeditationGuide import meditation
from ..StudentComp.AIConc import chat
def selector():
    return rx.center(
        rx.box(
        rx.vstack(
        rx.text("Select your role:", font_size = "30px"),
        rx.button("Teacher", font_size = "30px",
                    cursor="pointer",
                    on_click=rx.redirect("/teach")),
        rx.button("Student", font_size = "30px",
                    background_color="black",
                    padding="20px",
                    cursor="pointer",
                    on_click=rx.redirect("/student")),
    ),
height="100h",
display="flex",
justify="center",
background_color="#8f808c",
        )
            )
def Teach():
    return rx.vstack(
        rx.heading("Welcome Teacher! You can create your classroom here."),
        rx.input(placeholder="Enter School name",
                 on_change=TeacherAddClasses.set_schoolname),
        rx.input(placeholder="Enter your name...",
                 on_change=TeacherAddClasses.set_teach_name),
        rx.input(placeholder="Enter Class name eg: 11-B", 
                 on_change=TeacherAddClasses.set_classname),
        rx.button("Create Class", on_click=TeacherAddClasses.create_class),
        rx.cond(
            TeacherAddClasses.class_created,
            rx.text(f"Class created successfully! your join code is: {TeacherAddClasses.code}"),
        ),
        rx.button("See features", on_click=rx.redirect("/teachfeats")),
    )
def Bud():
    return rx.vstack(
        rx.heading("Welcome mate! You can enter your join code here to join your classroom."),
        rx.input(placeholder="Enter your name", on_change=TeacherAddClasses.set_st_name),       
        rx.input(placeholder="Enter code here...", on_change=TeacherAddClasses.set_st_code),
        rx.button("Join Class", on_click=lambda: TeacherAddClasses.join_class(TeacherAddClasses.newname, TeacherAddClasses.st_code)),
        rx.button("See features", on_click=rx.redirect("/studfeats")),
        rx.fragment()
        )
app=rx.App()
app.add_page(selector, route="/")
app.add_page(Teach, route="/teach")
app.add_page(Bud, route="/student")
app.add_page(BudUI, route="/studfeats")
app.add_page(TeachUI, route="/teachfeats")
app.add_page(GiveCompUI, route ="/studgivecomp")
app.add_page(chat, route="/studAI")
app.add_page(meditation, route="/med")
app.add_page(
    ViewComplaints,
    route="/teachseecomp",
    on_load=Complaint.GetComplaints,
)
app.add_page(ShowInfo, route="/teachshowinfo", on_load=GetStud.load_buds)
app.add_page(DeadlineUI, route="/teachdeadlines")
app.add_page(
    TableView,
    route="/studtabview",
    on_load=Deadline.SeeDeadline,
)