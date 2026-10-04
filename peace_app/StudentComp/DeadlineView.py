import reflex as rx
from ..TeachComp.DeadlineSet import Deadline
class View(rx.State):
    @rx.event
    def TableView():
        return(rx.table.root(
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

        ))