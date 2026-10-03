import reflex as rx
from sqlmodel import select, SQLModel, Field
class Complaint(SQLModel, table=True):
    id: int = Field(default=None, primary_key=True)
    complaint_type: str
    complaint_description: str