# pip install rich
from rich.console import Console
from rich.table import Table
from rich.panel import Panel
from rich import box
from rich.prompt import Prompt, Confirm, IntPrompt, FloatPrompt
from rich import print
console = Console()



class Person:
     def __init__(self,person_id,name,phone): 
        self.person_id = person_id
        self.name = name
        self.phone = phone
     def __str__ (self) :
        return f"{self.person_id}-{self.name}-{self.phone}"
    

class Doctor(Person):

    def __init__(self,person_id,name,phone,start_hour=9,end_hour=13):
        super().__init__(person_id,name,phone)
        self.start_hour = start_hour
        self.end_hour = end_hour

    def visit_fee(self):
        raise NotImplementedError("Each doctor type must define its visit fee")

    def time_slots(self):
        slots = []

        for hour in range(self.start_hour, self.end_hour):
            slots.append(f"{hour:02d}:00")
            slots.append(f"{hour:02d}:30")

        return slots
class GeneralDoctor(Doctor):
     def visit_fee(self):
            return 20
class Specialist(Doctor):
    def __init__(self,person_id,name,phone,specialty,start_hour=9,end_hour=13):
        super().__init__(person_id,name,phone,start_hour,end_hour)
        self.specialty = specialty

        def visit_fee(self):
             return 50

class Patient(Person):
    pass 
class Appointment:
    pass
class Clinic:
    pass

def main () :
    pass
main()
