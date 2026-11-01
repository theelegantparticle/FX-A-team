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
                    rx.table.cell("date", color="#183D35", background_color="#F4F1E8", border="1px solid #183D35"),
                    rx.table.cell("deadline", color="#183D35", background_color="#F4F1E8", border="1px solid #183D35"),
                    rx.table.cell("additional information", color="#183D35", background_color="#F4F1E8", border="1px solid #183D35")
                )
            ),
            rx.table.body(rx.foreach(
                Deadline.deadline_list,
                lambda dln:rx.table.row(
                    rx.table.cell(dln["date"], color="#183D35", background_color="#F4F1E8", border="1px solid #183D35"),
                    rx.table.cell(dln["deadline"], color="#183D35", background_color="#F4F1E8", border="1px solid #183D35"),
                    rx.table.cell(dln["info"], color="#183D35", background_color="#F4F1E8", border="1px solid #183D35")
                )

            )),
            color="#183D35",
            background_color="#F4F1E8",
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