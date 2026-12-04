# Clinic Appointments — Group B

Python final project: a clinic appointment system for 30-minute slots,
with doctors, patients, booking, cancellation, daily schedule and
patient history.

## Group members and roles

| Role | Name | GitHub |
|------|------|--------|
| Team leader (repo, menu loop, review & merge PRs, tag v1.0) | ... | @... |
| Models (models.py: classes, inheritance, polymorphism, properties) | ... | @... |
| Storage (storage.py, data/, error handling) | ... | @... |
| UI (ui.py, rich banner, tables, prompts, colours) | ... | @... |
| Charts & tests (charts.py, manual test scenarios) | ... | @... |

## Features

1. Add doctor (general or specialist, working hours, specialty)
2. Register patient (unique ID + phone)
3. Show doctors table (ID, Name, Type, Specialty, Hours, Fee)
4. Book appointment (only inside working hours, only free slots)
5. Cancel appointment (slot becomes free again)
6. Doctor schedule for one day (Free / Booked + patient name)
7. Patient history with the total of active visit fees
8. Bar chart of active appointments per doctor
9. Save and exit

## Rules

- Slots are 30 minutes, from start_hour to end_hour (default 9–13 → 8 slots).
- A doctor has at most one active appointment per date + time.
- A patient cannot have two active appointments at the same date + time
  (even with two different doctors).
- Cancelled appointments free the slot and are not counted in the total fee.
- General visit = 20, specialist visit = 50, computed polymorphically
  through Doctor.visit_fee().

## Class diagram (text)
