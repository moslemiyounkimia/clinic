
# pip install rich
from rich.console import Console
from rich.table import Table
from rich.panel import Panel
from rich import box
from rich.prompt import Prompt, Confirm, IntPrompt, FloatPrompt
from rich import print
console = Console()

# ---- banner (replaces the old ASCII art) ----             # (7بنر برنامه (از جزوه صفحه 
def showbanner():
    console.print(Panel.fit("[bold cyan]𝕔𝕝𝕚𝕟𝕚𝕔[/bold cyan]\n[dim]Final Project - Grop -B- [/dim]",
    border_style="cyan", box=box.DOUBLE, padding=(1, 6)))

# ---- colored messages ----                  # چاپ پیام رنگی(از جزوه صفحه 7) 
def printSuccess(messages):
    console.print(f"[bold green]Success:[/bold green] book added.")
def printWarning(messages):
    console.print("[yellow]Warning:[/yellow] only 1 copy left.")
def printError():
    console.print("[bold red]Error:[/bold red] member not found.")

#  تابع کمکی جدول صفحه 7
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

    #منو برنامه (از صفحه 4)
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
 # تابع ورودی گرفتن از کاربر (از جزوه صفحه 7)
    # کاربر نمیتواند ورودی اشتباه واردکندprompt با تابع 
def get_text(prompt_text):                                          # با کمک هوش مصنوعی
    return Prompt.ask(prompt_text)
def get_int(prompt_text):
    return IntPrompt(prompt_text)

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
    