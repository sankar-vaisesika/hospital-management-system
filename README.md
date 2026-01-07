🏥 Hospital Management System – DRF Project Documentation
🔹 Project Objective

To build a Hospital Management System using Django Rest Framework with a three-panel architecture:

Admin

Doctor

Patient

The project follows explicit business logic inside APIViews without using Django signals, ensuring full control and clarity.

🔹 Tech Stack

Django

Django REST Framework

Custom User Model

APIView-based architecture

🔹 Project Structure
accounts/
doctors/
patients/

🔹 Authentication & User Roles

Custom User model extends AbstractUser

Role field defines access:

admin

doctor

patient

🔹 Profile Design

DoctorProfile and PatientProfile are separate models

One-to-One relationship with User

Role-specific data stored in respective profile tables

🔹 Registration Flow

User registers via /accounts/register/

User is created using secure password hashing

Based on role:

DoctorProfile is created

OR PatientProfile is created

No Django signals used

🔹 Doctor Module Features

View own profile

Update own profile

Public doctor listing

Admin can delete doctors

🔹 Patient Module Features

View own profile

Update own profile

Admin can list patients

Admin can delete patients

🔹 Security & Access Control

Role-based checks inside APIViews

Admin-only destructive actions

Users can only access their own profile

