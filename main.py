from rich.panel import Panel
from rich.prompt import Prompt
from charts import appointments_chart
from models import Clinic, GeneralDoctor, Patient, Specialist
from storage import load_data, save_data
from ui import show_doctors_table, show_menu, show_patient_history, show_schedule, console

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