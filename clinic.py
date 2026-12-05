import os
import json
import datetime
from rich import box
from rich.console import Console
from rich.prompt import Prompt, IntPrompt
from rich.panel import Panel
from rich.table import Table
import matplotlib.pyplot as plt
from charts import appointments_chart
class Person:
    def __init__(self, person_id, name, phone) :
        self.person_id = person_id
        self.name = name
        self.phone = phone

class Doctor(Person):
    def __init__(self, person_id, name, phone, start_hour=9, end_hour=13) :
        super().__init__(person_id, name, phone)
        self.start_hour = start_hour
        self.end_hour = end_hour

    def visit_fee(self):
        return 0

    def get_slots(self):
        slots = []
        current_time = datetime.datetime.strptime(f"{self.start_hour:02d}:00", "%H:%M")
        end_time = datetime.datetime.strptime(f"{self.end_hour:02d}:00", "%H:%M")
        while current_time < end_time:
            slots.append(current_time.strftime("%H:%M"))
            current_time += datetime.timedelta(minutes=30)
        return slots

class GeneralDoctor(Doctor):
    def visit_fee(self):
        return 20

class Specialist(Doctor):
    def __init__(self, person_id, name, phone, specialty, start_hour=9, end_hour=13):
        super().__init__(person_id, name, phone, start_hour, end_hour)
        self.specialty = specialty

    def visit_fee(self):
        return 50

class Patient(Person):
    def __init__(self, person_id, name, phone):
        super().__init__(person_id, name, phone)
        self.history = []

class Appointment:
    def __init__(self, appt_id, doctor_id, patient_id, date, time, fee):
        self.appt_id = appt_id
        self.doctor_id = doctor_id
        self.patient_id = patient_id
        self.date = date
        self.time = time
        self.fee = fee
        self.status = "active"

    @property
    def fee(self):
        return self._fee

    @fee.setter
    def fee(self, value):
        if value < 0:
            raise ValueError("Visit fee cannot be negative.")
        self._fee = value

class Clinic:
    def __init__(self):
        self.doctors = []
        self.patients = []
        self.appointments = []

    def add_doctor(self, doctor):
        self.doctors.append(doctor)

    def add_patient(self, patient):
        self.patients.append(patient)

    def book_appointment(self, doctor_id, patient_id, date, time):
        doctor = next((d for d in self.doctors if d.person_id == doctor_id), None)
        patient = next((p for p in self.patients if p.person_id == patient_id), None)

        if not doctor:
            return "Error:Doctor not found! "
        if not patient:
            return "Error:Patient not found!"

        try:
            datetime.datetime.strptime(date, "%Y-%m-%d")
            datetime.datetime.strptime(time, "%H:%M")
        except ValueError:
            return "Invalid Date format (YYYY-MM-DD) or time (HH:MM)!"

        if time not in doctor.get_slots():
            return "Error: This time is outside the doctor's working hours!"

        for appt in self.appointments:
            if (appt.doctor_id == doctor_id and appt.date == date and 
                appt.time == time and appt.status == "active"):
                return "Error:This time slot is already booked for this doctor."

        for appt in self.appointments:
            if (appt.patient_id == patient_id and appt.date == date and 
                appt.time == time and appt.status == "active"):
                return "Error:This patient has another appointment at this time!"

        new_id = f"A-{len(self.appointments) + 1}"
        fee = doctor.visit_fee()
        new_appt = Appointment(new_id, doctor_id, patient_id, date, time, fee)
        
        self.appointments.append(new_appt)
        patient.history.append(new_appt)
        return f"appointment {new_id} successfully booked for {date} at  {time} with fee  {fee}"

    def cancel_appointment(self, appt_id):
        for appt in self.appointments:
            if appt.appt_id == appt_id:
                if appt.status == "cancelled":
                    return "Error:This appointment has already been cancelled ."
                appt.status = "cancelled"
                return f"appointment{appt_id} successfully cancelled. "
        return "Error:appointment not found!"

DATA_DIR = "data"
if not os.path.exists(DATA_DIR):
    os.makedirs(DATA_DIR)

def save_data(clinic):
    docs = [{"id": d.person_id, "name": d.name, "phone": d.phone, "type": type(d).__name__, 
             "spec": getattr(d, 'specialty', ''), "start": d.start_hour, "end": d.end_hour} for d in clinic.doctors]
    
    pats = [{"id": p.person_id, "name": p.name, "phone": p.phone} for p in clinic.patients]
    
    appts = [{"id": a.appt_id, "doc": a.doctor_id, "pat": a.patient_id, "date": a.date, 
              "time": a.time, "status": a.status, "fee": a.fee} for a in clinic.appointments]

    with open(f"{DATA_DIR}/doctors.json", "w", encoding="utf-8") as f:
        json.dump(docs, f, ensure_ascii=False, indent=4)
    with open(f"{DATA_DIR}/patients.json", "w", encoding="utf-8") as f:
        json.dump(pats, f, ensure_ascii=False, indent=4)
    with open(f"{DATA_DIR}/appointments.json", "w", encoding="utf-8") as f:
        json.dump(appts, f, ensure_ascii=False, indent=4)

def load_data(clinic):
    try:
        with open(f"{DATA_DIR}/doctors.json", "r", encoding="utf-8") as f:
            docs = json.load(f)
            for d in docs:
                if d["type"] == "Specialist":
                    clinic.add_doctor(Specialist(d["id"], d["name"], d["phone"], d["spec"], d["start"], d["end"]))
                else:
                    clinic.add_doctor(GeneralDoctor(d["id"], d["name"], d["phone"], d["start"], d["end"]))
    except FileNotFoundError:
        pass

    try:
        with open(f"{DATA_DIR}/patients.json", "r", encoding="utf-8") as f:
            pats = json.load(f)
            for p in pats:
                clinic.add_patient(Patient(p["id"], p["name"], p["phone"]))
    except FileNotFoundError:
        pass

    try:
        with open(f"{DATA_DIR}/appointments.json", "r", encoding="utf-8") as f:
            appts = json.load(f)
            for a in appts:
                appt = Appointment(a["id"], a["doc"], a["pat"], a["date"], a["time"], a["fee"])
                appt.status = a["status"]
                clinic.appointments.append(appt)
                patient = next((p for p in clinic.patients if p.person_id == a["pat"]), None)
                if patient:
                    patient.history.append(appt)
    except FileNotFoundError:
        pass

console = Console()
def showbanner():
    console.print(Panel.fit("[bold cyan]𝕔𝕝𝕚𝕟𝕚𝕔[/bold cyan]\n[dim]Final Project - Grop -B- [/dim]",
    border_style="cyan", box=box.DOUBLE, padding=(1, 6)))
def show_menu():
    console.print("\n[bold yellow]---MENU---[/bold yellow]")
    console.print("1) Add doctor ")                               #افزودن پزشک عمومی یا متخصص(نوع،ساعت کار،تخصص)
    console.print("2) Register patient ")                          #ثبت بیمار با شناسه یکتا و تلفن
    console.print("3) Show doctors ")                              #جدول پزشکان:شناسه ، نام،نوع،تخصص ، ساعت کار ،ویزیت
    console.print("4) Book appointment ")                          #نوبت برای پزشک، بیمار ،تاریخ و ساعت ؛ فقط در بازه کاری و روی بازه آزاد
    console.print("5) Cancel appointment ")                        # وآزاد شدن بازهcancelledلغو نوبت با شناسه؛وضعیت 
    console.print("6) Doctor schedule ")                           #جدول برنامه یک پزشک در یک روز :هر بازه آزاد (سبز)یا رزرو (با نام بیمار)
    console.print("7) Patient history ")                           #جدول نوبت های یک بیمار و جمع هزینه های ویزیت های انجام شده
    console.print("8) Chart ")                                     #نمودار تعداد نوبت های هر پزشک
    console.print("9) Exit ")                                      #ذخیره و خروج

def show_doctors_table(clinic):
    table = Table(title="Doctors List", box=None)
    table.add_column("ID", style="cyan")
    table.add_column("Name", style="magenta")
    table.add_column("Type")
    table.add_column("Specialty")
    table.add_column("Hours")
    table.add_column("Fee", style="green")
    box=box.ROUNDED
    for d in clinic.doctors:
        spec = getattr(d, 'specialty', '-')
        doc_type = "Specialist" if type(d).__name__ == "Specialist" else "General"
        hours = f"{d.start_hour:02d}:00-{d.end_hour:02d}:00"
        table.add_row(d.person_id, d.name, doc_type, spec, hours, str(d.visit_fee()))
    console.print(table)

def show_schedule(clinic, doctor_id, date):
    doctor = next((d for d in clinic.doctors if d.person_id == doctor_id), None)
    if not doctor:
        console.print("[bold red]Doctor not found![/bold red]")
        return
    
    table = Table(title=f"Schedule: {doctor.name} - {date}", box=None)
    table.add_column("Time", style="cyan")
    table.add_column("Status")
    table.add_column("Patient")
    
    for slot in doctor.get_slots():
        appt = next((a for a in clinic.appointments if a.doctor_id == doctor_id and a.date == date and a.time == slot and a.status == "active"), None)
        if appt:
            patient = next((p for p in clinic.patients if p.person_id == appt.patient_id), None)
            table.add_row(slot, "[bold red]Booked[/bold red]", patient.name if patient else "Unknown")
        else:
            table.add_row(slot, "[bold green]Free[/bold green]", "-")
    console.print(table)

def show_patient_history(clinic, patient_id):
    patient = next((p for p in clinic.patients if p.person_id == patient_id), None)
    if not patient:
        console.print("[bold red] Patient not found! [/bold red]")
        return
        
    table = Table(title=f"History: {patient.name}", box=None)
    table.add_column("Date", style="cyan")
    table.add_column("Time")
    table.add_column("Doctor")
    table.add_column("Status")
    table.add_column("Fee", style="green")
    
    total = 0
    for a in patient.history:
        doctor = next((d for d in clinic.doctors if d.person_id == a.doctor_id), None)
        doc_name = doctor.name if doctor else "Unknown"
        status_color = "green" if a.status == "active" else "red"
        table.add_row(a.date, a.time, doc_name, f"[{status_color}]{a.status}[/{status_color}]", str(a.fee))
        if a.status == "active":
            total += a.fee
            
    console.print(table)
    console.print(f"[bold] cost to active visits: [green]{total}[/green][/bold]")

def show_chart(clinic):
    if not clinic.doctors:
        console.print("[yellow]No doctors have been registered yet![/yellow]")
        return

    names = []
    counts = []
    for d in clinic.doctors:
        names.append(d.name)
        count = sum(1 for a in clinic.appointments if a.doctor_id == d.person_id and a.status == "active")
        counts.append(count)

    plt.figure(figsize=(8, 5))
    plt.bar(names, counts, color="skyblue", edgecolor="black")
    plt.title("Active Appointments per Doctor")
    plt.xlabel("Doctor Name")
    plt.ylabel("Number of Appointments")
    
    plt.savefig("appointments_chart.png")
    console.print("[green]Chart generated and saved to appointments_chart.png ذخیره شد.[/green]")
    try:
        plt.show()
    except:
        pass

def main():
    console.print(Panel("Login to Clinic System", style="bold yellow"))
    user = Prompt.ask("Username")
    pwd = Prompt.ask("Password", password=True)
    if user != "admin" or pwd != "Py12345":
        console.print("[bold red]Incorrect username or password! Please try again.[/bold red]")
        return

    clinic = Clinic()
    load_data(clinic)

    while True:
        console.print("\n")
        show_menu()
        choice = Prompt.ask("select an option", choices=["1","2","3","4","5","6","7","8","9"])

        if choice == "1":
            d_id = Prompt.ask("doctor ID(e.g. D-3)")
            name = Prompt.ask("doctor name")
            phone = Prompt.ask("Phone number")
            is_spec = Prompt.ask("Is specialist?(y/n)", choices=["y","n"])
            
            if is_spec == "y":
                spec = Prompt.ask("Specialty (e.g. Cardiology)")
                clinic.add_doctor(Specialist(d_id, name, phone, spec))
            else:
                clinic.add_doctor(GeneralDoctor(d_id, name, phone))
            console.print("[bold green]Doctor added successfully.[/bold green]")
            save_data(clinic)

        elif choice == "2":
            p_id = Prompt.ask("Patient ID(e.g. P-1)")
            name = Prompt.ask("Patient name")
            phone = Prompt.ask("Phone number")
            clinic.add_patient(Patient(p_id, name, phone))
            console.print("[bold green]Patient registered successfully.[/bold green]")
            save_data(clinic)

        elif choice == "3":
            show_doctors_table(clinic)

        elif choice == "4":
            d_id = Prompt.ask("doctor ID")
            p_id = Prompt.ask("Patient ID")
            date = Prompt.ask("Date (YYYY-MM-DD)")
            time = Prompt.ask("Time (HH:MM)")
            result = clinic.book_appointment(d_id, p_id, date, time)
            if "successfully" in result:
                console.print(f"[bold green]{result}[/bold green]")
                save_data(clinic)
            else:
                console.print(f"[bold red]{result}[/bold red]")

        elif choice == "5":
            a_id = Prompt.ask("Appointment ID(e.g. A-1)")
            result = clinic.cancel_appointment(a_id)
            if "successfully" in result:
                console.print(f"[bold green]{result}[/bold green]")
                save_data(clinic)
            else:
                console.print(f"[bold red]{result}[/bold red]")

        elif choice == "6":
            d_id = Prompt.ask("Doctor ID")
            date = Prompt.ask("Date (YYYY-MM-DD)")
            show_schedule(clinic, d_id, date)

        elif choice == "7":
            p_id = Prompt.ask("Patient ID")
            show_patient_history(clinic, p_id)

        elif choice == "8":
            chart_path = appointments_chart(clinic)
            if chart_path:
                console.print(f"[green]Chart saved to {chart_path}[/green]")

        elif choice == "9":
            save_data(clinic)
            console.print("[bold red]Data saved. Goodbye![/bold red]")
            break

if __name__ == "__main__":
        main()
