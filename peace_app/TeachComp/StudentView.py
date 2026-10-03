import reflex as rx
from Foundations import Settingvariables 
def ShowInfo():
    with rx.session() as session:
        result=select(Settingvariables.Students).all()
