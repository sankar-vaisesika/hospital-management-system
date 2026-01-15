🏥 Hospital Management System – DRF Project Documentation
🔹 Project Objective

To build a Hospital Management System using Django Rest Framework with a three-panel architecture:

Admin

Doctor

Patient

The system is designed with explicit business logic inside APIViews, without using Django signals, to ensure clarity, predictability, and full control over application behavior.

🔹 Tech Stack

Django

Django REST Framework

Custom User Model (AbstractUser)

APIView-based architecture

Role-based access control (RBAC)

🔹 Project Structure
accounts/
doctors/
patients/
subscriptions/
appointments/

🔹 Authentication & User Roles

Custom User model extends AbstractUser

role field determines system access

Supported Roles:

admin – Full system access

doctor – Medical professional access

patient – Healthcare consumer access

Role-based authorization is enforced inside APIViews, not serializers or permissions.

🔹 Profile Architecture

The system follows a profile-based role extension pattern:

DoctorProfile

One-to-One relationship with User

Stores professional information such as:

Department (currently as a CharField)

Experience

Consultation fee

Specialization

PatientProfile

One-to-One relationship with User

Stores personal information such as:

Gender

Age

Each user has only one role-specific profile, ensuring data integrity.

🔹 Registration Flow

User registers via /accounts/register/

User record is created with secure password hashing

Based on role:

DoctorProfile is created for doctors

PatientProfile is created for patients

Profile creation is handled explicitly inside the view

No Django signals are used

This approach ensures transparent and traceable registration logic.

🔹 Doctor Module
Features

View own profile

Update own profile

Public doctor listing (accessible to all users)

Public doctor detail view (used for consultation selection)

Admin can delete doctor accounts

Access Rules

Doctors can only modify their own profile

Patients can only view doctor details

Admin has full control

🔹 Patient Module
Features

View own profile

Update own profile

View appointment history

View subscription status

Admin can list all patients

Admin can delete patient accounts

Access Rules

Patients can access only their own data

Admin-only access for management operations

🔹 Subscription Management Module
Purpose

Subscriptions control whether a patient is eligible to consult doctors.

Design

Subscription is linked to PatientProfile

A patient can have multiple subscriptions (history)

Only one active subscription is allowed at a time

Features

Patients can purchase a subscription

Subscription validity is time-based

Appointment booking requires an active subscription

🔹 Appointment Module
Purpose

Appointments represent consultations between patients and doctors.

Design

Appointment connects:

PatientProfile

DoctorProfile

Includes date, time, and status

Business Rules

Only patients can book appointments

Active subscription is mandatory

Past dates are not allowed

Doctors can update appointment status

Patients and doctors can view only their own appointments

🔹 Department (Current Status)

Department is currently stored as a text field in DoctorProfile

Used for informational and filtering purposes

No separate department management module exists yet

📌 This design supports future normalization into a dedicated Department model.

🔹 Security & Access Control

Role-based checks enforced in every APIView

Admin-only access for destructive operations

No user can access another user’s private profile

Business rules enforced at the view level

🔹 Design Principles Followed

Explicit business logic (no signals)

Clear separation of concerns

Role-based architecture

Scalable relational design

Interview-friendly and maintainable codebase