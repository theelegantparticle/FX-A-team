import reflex as rx
from sqlmodel import select, SQLModel
class Complaint(SQLModel, table=True):
    id: int = rx.Field(default=None, primary_key=True)
    complaint_type: str
    complaint_description: str

    