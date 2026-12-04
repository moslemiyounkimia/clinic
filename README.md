# Clinic Appointments System - Group B

## 👥 Group Members & Roles

* خانم مسلمیون (Team Leader & UI)
    * ساخت ریپازیتوری روی GitHub و دعوت اعضا.
    * طراحی رابط کاربری با کتابخانه rich (بنر، جداول، پرسش‌ها و رنگ‌بندی).
    * مدیریت حلقه اصلی برنامه (Menu Loop) در main.py.
    * بازبینی، ادغام Pull Request ها و ثبت تگ نهایی v1.0.

* طاها غفاری مقدم (Models, Storage & Charts)
    * طراحی کلاس‌ها و منطق شیءگرایی در models.py (وراثت، چندریختی، property).
    * پیاده‌سازی سیستم ذخیره و بازیابی اطلاعات در storage.py و پوشه data/.
    * رسم نمودار میله‌ای با matplotlib در charts.py.
    * تست دستی سناریوهای خطا (تداخل نوبت، تاریخ غلط و...).

## 📝 Project Description
A clinic appointment system built with Python. The application allows registering doctors (General and Specialist) and patients, booking 30-minute appointment slots, preventing time conflicts, cancelling appointments, viewing a doctor's daily schedule, and viewing a patient's history with total fees. 

The system fully implements Object-Oriented Programming (OOP) principles, including:
- Multi-level inheritance: Person ← Doctor ← GeneralDoctor / Specialist
- Polymorphism: visit_fee() calculates different prices for General (20) and Specialist (50) doctors.
- Encapsulation: Using @property for validation (e.g., ensuring fees are not negative).

## ⚙️ Installation & How to Run
1. Make sure Python is installed on your system.
2. Install the required libraries by running the following command in your terminal:
   `bash
   pip install -r requirements.txt


   login credentials:

   username:admin
   
   password:Py12345
