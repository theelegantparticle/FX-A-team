import reflex as rx
from .Settingvariables import *
from .Homepage import MusicPlayer
from ..StudentComp.AntiBullying import GiveCompUI
from ..StudentComp.StudHome import BudUI
from ..TeachComp.TeachHome import TeachUI
from ..TeachComp.JoinClass import JoinClassPage
from ..TeachComp.DeadlineSet import Deadline, DeadlineUI, TeachTableView
from ..TeachComp.StudentView import GetStud, ShowInfo
from ..TeachComp.VewComplaint import Complaint, ViewComplaints
from ..StudentComp.DeadlineView import TableView
from ..StudentComp.MeditationGuide import meditation, teacher_meditation
from ..StudentComp.AIConc import chat
def selector():
    return rx.center(
        rx.image(
            src=rx.asset("auxilarlogo.png"),
            alt="Logo",
            position="absolute",
            top="20px",
            left="20px",
            width="100px",
            height="auto",
            z_index="1",
        ),
        rx.box(
            rx.vstack(
                rx.text(
                    "Select your role:",
                    width="100%",
                    text_align="center",
                    font_size="30px",
                    color="#D9D3C3",
                ),
                rx.vstack(
                    rx.button(
                        "Teacher",
                        font_size="30px",
                        padding="20px",
                        cursor="pointer",
                        on_click=rx.redirect("/teach"),
                    ),
                    rx.button(
                        "Student",
                        font_size="30px",
                        padding="20px",
                        cursor="pointer",
                        on_click=rx.redirect("/student"),
                    ),
                    align="center",
                ),
                width="100%",
                height="100%",
                align="center",
                justify="center",
            ),
            width="30%",
            height="40%",
            background_color="#183D35",
            border_radius="30px",
        ),
        width="100%",
        height="100vh",
        align="center",
        justify="center",
        background_color="#D9D3C3",
    )
def Teach():
    return rx.center(
        rx.image(
        src=rx.asset("auxilarlogo.png"),
        alt="Logo",
        position="absolute",
        top="20px",
        left="20px",
        width="100px",
        height="auto",
        ),
        rx.box(
        rx.vstack(
        rx.text("Welcome Teacher! You can create your classroom here", color="#D9D3C3"),
        rx.input(placeholder="Enter School name",
                 align="center",
                 on_change=TeacherAddClasses.set_schoolname),
        rx.input(placeholder="Enter your name...",
                 align="center",
                 on_change=TeacherAddClasses.set_teach_name),
        rx.input(placeholder="Enter Class name eg: 11-B", 
                 align="center",
                 on_change=TeacherAddClasses.set_classname),
        rx.button("Create Class", on_click=TeacherAddClasses.create_class),
        rx.text("Already created a class?", color="#D9D3C3"),
        rx.button("Join class", on_click=rx.redirect("/joinclass")),
        ),
        background_color="#183D35",
        padding="50px",
        border_radius="30px",
        ),height="100vh",
        background_color="#D9D3C3",
    )
def Bud():
    return rx.center(
                rx.image(
        src=rx.asset("auxilarlogo.png"),
        alt="Logo",
        position="absolute",
        top="20px",
        left="20px",
        width="100px",
        height="auto",
                ),
        rx.box(
        rx.vstack(
        rx.text("Welcome mate! You can enter your join code here to join your classroom.", color="#D9D3C3"),
        rx.input(placeholder="Enter your name", on_change=TeacherAddClasses.set_st_name),       
        rx.input(placeholder="Enter code here...", on_change=TeacherAddClasses.set_st_code),
        rx.button("Join Class", on_click=lambda: TeacherAddClasses.join_class(TeacherAddClasses.newname, TeacherAddClasses.st_code)),
        rx.fragment()
        ),background_color="#183D35",
        padding="50px",
        border_radius="30px",
    ),height="100vh",
    background_color="#D9D3C3",
    )
app=rx.App(style={
    "body": {
        "background_color": "#D9D3C3",
        "color": "#183D35",
    },
    rx.text: {
        "color": "#183D35",
    },
    rx.heading: {
        "color": "#183D35",
    },
    rx.button: {
        "background_color": "#D5DFD0",
        "color": "#29483F",
        "_hover": {
            "background_color": "#C1D0BD",
        },
    },
    rx.input: {
        "background_color": "#F4F1E8",
        "color": "#183D35",
        "border_color": "#183D35",
    },
    ".rt-TextFieldRoot .rt-TextFieldInput::placeholder": {
        "color": "#788078",
    },
    rx.table.root: {
        "background_color": "#F4F1E8",
        "color": "#183D35",
    },
})
app.app_wraps[(1, "MusicPlayer")] = lambda _: rx.fragment(MusicPlayer())
app.add_page(selector, route="/")
app.add_page(Teach, route="/teach")
app.add_page(Bud, route="/student")
app.add_page(BudUI, route="/studhome")
app.add_page(TeachUI, route="/teachhome", on_load=TeacherAddClasses.load_class_code)
app.add_page(GiveCompUI, route ="/studgivecomp")
app.add_page(chat, route="/studAI")
app.add_page(meditation, route="/med")
app.add_page(meditation, route="/studmed")
app.add_page(teacher_meditation, route="/teachmed")
app.add_page(
    ViewComplaints,
    route="/teachseecomp",
    on_load=Complaint.GetComplaints,
)
app.add_page(JoinClassPage, route="/joinclass")
app.add_page(ShowInfo, route="/teachshowinfo", on_load=GetStud.load_buds)
app.add_page(DeadlineUI, route="/teachdeadlines")
app.add_page(
    TableView,
    route="/studtabview",
    on_load=Deadline.SeeDeadline,
)
app.add_page(
    TeachTableView,
    route="/teachseetab",
    on_load=Deadline.SeeDeadline,
)