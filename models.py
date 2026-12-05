class Person:
    def init(self, person_id, name, phone):
        self.person_id = person_id
        self.name = name
        self.phone = phone

class Doctor(Person):
    def init(self, person_id, name, phone, start_hour=9, end_hour=13):
        super().__init__(person_id, name, phone)
        self.start_hour = start_hour  # اینجا از property استفاده میشه
        self.end_hour = end_hour

    # کپسوله‌سازی (Property)
    @property
    def start_hour(self):
        return self._start_hour

    @start_hour.setter
    def start_hour(self, value):
        if value < 0 or value > 23:
            raise ValueError("ساعت شروع باید بین 0 تا 23 باشد")
        self._start_hour = value

    def visit_fee(self):
        return 0

    def get_slots(self):
        slots = []
        for hour in range(self.start_hour, self.end_hour):
            slots.append(f"{hour:02d}:00")
            slots.append(f"{hour:02d}:30")
        return slots

class GeneralDoctor(Doctor):
    def visit_fee(self):
        return 20

class Specialist(Doctor):
    def init(self, person_id, name, phone, specialty, start_hour=9, end_hour=13):
        super().__init__(person_id, name, phone, start_hour, end_hour)
        self.specialty = specialty

    def visit_fee(self):
        return 50

class Patient(Person):
    def init(self, person_id, name, phone):
        super().__init__(person_id, name, phone)
        self.history = [] # لیست کدهای نوبت بیمار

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
