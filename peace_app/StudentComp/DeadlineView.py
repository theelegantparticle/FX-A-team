import reflex as rx
from ..TeachComp.DeadlineSet import Deadline
from ..Foundations.Homepage import Budsidebar
def TableView():
    return rx.box(
        Budsidebar(),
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