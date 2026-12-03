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
    def __init__(self, person_id, name, phone):
        super().__init__(person_id, name, phone)
        self.history=[]
         class Appointment:
    def init(self, appt_id, doctor_id, patient_id, date, time, fee):
        self.appt_id = appt_id
        self.doctor_id = doctor_id
        self.patient_id = patient_id
        self.date = date
        self.time = time
        self.fee = fee
        self.status = "active"
class Appointment:
    def init(self, appt_id, doctor_id, patient_id, date, time, fee):
        self.appt_id = appt_id
        self.doctor_id = doctor_id
        self.patient_id = patient_id
        self.date = date
        self.time = time
        self.fee = fee
        self.status = "active"

class Clinic:
    def init(self):
        self.doctors = []
        self.patients = []
        self.appointments = []

    def add_doctor(self, doctor):
        self.doctors.append(doctor)

    def add_patient(self, patient):
        self.patients.append(patient)

    def book(self, doctor_id, patient_id, date, time):
        # پیدا کردن دکتر و بیمار
        doctor = next((d for d in self.doctors if d.person_id == doctor_id), None)
        patient = next((p for p in self.patients if p.person_id == patient_id), None)

        if not doctor: return "پزشک پیدا نشد!"
        if not patient: return "بیمار پیدا نشد!"

        # چک کردن ساعت کاری
        if time not in doctor.get_slots():
            return "این ساعت خارج از ساعت کاری پزشک است!"

        # چک کردن تداخل برای دکتر
        for appt in self.appointments:
            if appt.doctor_id == doctor_id and appt.date == date and appt.time == time and appt.status == "active":
                return "این ساعت برای این پزشک رزرو شده است!"

        # چک کردن تداخل برای بیمار
        for appt in self.appointments:
            if appt.patient_id == patient_id and appt.date == date and appt.time == time and appt.status == "active":
                return "این بیمار در این ساعت نوبت دیگری دارد!"

        # ثبت نوبت
        new_id = f"A-{len(self.appointments) + 1}"
        fee = doctor.visit_fee()
        new_appt = Appointment(new_id, doctor_id, patient_id, date, time, fee)
        
        self.appointments.append(new_appt)
        patient.history.append(new_appt)
        return f"موفقیت! نوبت {new_id} ثبت شد. هزینه: {fee}"

    def cancel(self, appt_id):
        for appt in self.appointments:
            if appt.appt_id == appt_id:
                if appt.status == "cancelled":
                    return "این نوبت قبلا لغو شده است!"
                appt.status = "cancelled"
                return f"نوبت {appt_id} با موفقیت لغو شد."
        return "نوبت پیدا نشد!"



# ui&rich  بخش 
console = Console()
def showbanner():
    console.print(Panel.fit("[bold cyan]CLINIC[/bold cyan]\n[dim]Final Project - Grop -B- [/dim]",
    border_style="cyan", box=box.DOUBLE, padding=(1, 6)))
def printSuccess(messages):
    console.print(f"[bold green]Success:[/bold green] book added.")
def printWarning(messages):
    console.print("[yellow]Warning:[/yellow] only 1 copy left.")
def printError():
    console.print("[bold red]Error:[/bold red] member not found.")
def show_table(title, columns, rows):
    """columns = ["ID", "Title"], rows = [[1, "Python"], ...] (numbers are converted to str)"""
    #اضافه کردن ستونها
    table = Table(title=title, box=box.ROUNDED, header_style="bold magenta")
    for column in columns:
        table.add_column(column)
        #اضافه کردن سطر ها(یا ردیفها)
    for row in rows:
        table.add_row(*[str(cell) for cell in row]) # str() avoids a common rich error
        console.print(table)
    Console.print(table)
    #بخش اصلی برنامه و منوها

def main () :
    my_Clinic =Clinic
    showbanner()
    #  بابت اضافه کردن مقدار به آخر لیستappend استفاده از 
    my_Clinic.doctors.append()


    while True:
        console.print("\n[bold yellow]---MENU---[/bold yellow]")
        console.print("1) Add doctor ")                               #افزودن پزشک عمومی یا متخصص(نوع،ساعت کار،تخصص)
        console.print("2) Register patient ")                          #ثبت بیمار با شناسه یکتا و تلفن
        console.print("3) Show doctors ")                              #جدول پزشکان:شناسه ، نام،نوع،تخصص ، ساعت کار ،ویزیت
        console.print("4) Book appointment ")                          #نوبت برای پزشک، بیمار ،تاریخ و ساعت ؛ فقط در بازه کاری و روی بازه آزاد
        console.print("5) Cancel appointment ")                        # وآزاد شدن بازهcancelledلغو نوبت با شناسه؛وضعیت 
        console.print("6) Doctor schedule ")                           #جدول برنامه یک پزشک در یک روز :هر بازه آزاد (سبز)یا رزرو (با نام بیمار)
        console.print("7) Patient history ")                           #جدول نوبت های یک بیمار و جمع هزینه های ویزیت های انجام شده
        console.print("8) Chart ")                                     #نمودار تعداد نوبت های هر پزشک
        console.print("9) Exit ")  

        choice =Prompt.ask ("select an option" , choices=["1" ,"2" ,"3","4","5","6","7","8","9"])                      #  از صفحه 7 و 3 جزوه (حالت دستیار داره)prompt
        if choice == "1":
            doc_type = Prompt.ask("General (G) or Specialist (S)?").upper()                                     # نوشته شده استAIاین قسمت با کمک هوش مصنوعی 
            name = Prompt.ask("Enter Name")
            phone = Prompt.ask("Enter Phone")
        if doc_type == "G":
            doc = GeneralDoctor(f"D-{len(my_Clinic.doctors)+1}", name, phone, 9, 13)
            my_Clinic.doctors.append(doc)
            printSuccess(f"General Doctor {name} added!")
        elif doc_type == "S":
            spec = Prompt.ask("Enter Specialty")
            doc = Specialist(f"D-{len(my_Clinic.doctors)+1}", name, phone, 9, 13, spec)
            my_Clinic.doctors.append(doc)
            printSuccess(f"Specialist {name} added!")

        elif choice == "2":
            name = Prompt.ask("Enter Name")
            phone = Prompt.ask("Enter Phone")
            pat = Patient(f"P-{len(my_Clinic.patients)+1}", name, phone)
            my_Clinic.patients.append(pat)
            printSuccess(f"Patient {name} registered!")
                         
        elif choice == "3":
            rows = []
            for doc in my_Clinic.doctors:
                specialty = getattr(doc, 'specialty', '-')
                rows.append([doc.person_id, doc.name, type(doc).__name__, specialty, f"{doc.start_hour}-{doc.end_hour}", doc.visit_fee()])
            show_table("Doctors List", ["ID", "Name", "Type", "Specialty", "Hours", "Fee"], rows)

    main()
