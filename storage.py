import os
import json
import matplotlib.pyplot as plt
from models import Appointment, GeneralDoctor, Patient, Specialist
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
