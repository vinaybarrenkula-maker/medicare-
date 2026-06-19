# Book a Doctor - Diagrams and Documentation

This document converts the available project/PDF data into clean technical documentation and Mermaid diagrams for the Book a Doctor healthcare booking system.

Note: No PDF file was present in the workspace during generation. The documentation below is based on the existing project markdown files and the implemented source code.

## 1. Project Overview

Book a Doctor is a full-stack healthcare booking system for patients, doctors, and admins. It supports account registration, authentication, doctor discovery, appointment booking, prescription management, vitals tracking, dashboard analytics, email notifications, and secure media upload.

### Goals

| Goal | Description |
|---|---|
| Improve appointment access | Patients can search doctors and book appointments online. |
| Centralize patient records | Prescriptions, vitals, medical history, and appointment records are stored in one system. |
| Support hospital operations | Admins can view analytics and manage platform data. |
| Improve doctor workflow | Doctors can view appointments, add prescriptions, and track patient vitals. |
| Notify users | Email notifications are sent for registration, appointments, and reminders. |

## 2. System Context Diagram

```mermaid
flowchart LR
    Patient[Patient] -->|Register, login, search doctors, book appointments| System[Book a Doctor System]
    Doctor[Doctor] -->|Login, manage profile, view appointments, write prescriptions| System
    Admin[Admin] -->|Register, login, view analytics, manage records| System

    System -->|Confirmation and reminder emails| Email[Nodemailer Email Service]
    System -->|Uploaded prescription/profile files| Cloudinary[Cloudinary]
    System -->|Persist application data| MongoDB[(MongoDB)]
    System -->|AI symptom analysis when configured| OpenAI[OpenAI API]

    Email --> Patient
    Email --> Doctor
```

## 3. Technical Architecture

```mermaid
flowchart TB
    subgraph Client["Frontend"]
        React[React 19 + Vite]
        Router[React Router]
        Axios[Axios API Client]
        UI[Tailwind CSS UI]
    end

    subgraph Server["Backend"]
        Express[Express API Server]
        Auth[JWT Authentication Middleware]
        AdminAPI[Admin API]
        DoctorAPI[Doctor API]
        PatientAPI[Patient API]
        AppointmentAPI[Appointment API]
        PrescriptionAPI[Prescription API]
        VitalsAPI[Vitals API]
        Reminder[Node-Cron Reminder Service]
    end

    subgraph Data["Data and External Services"]
        MongoDB[(MongoDB)]
        Mail[Nodemailer SMTP]
        Cloudinary[Cloudinary Storage]
        OpenAI[OpenAI Symptom Assistant]
    end

    React --> Router
    React --> Axios
    Axios -->|HTTP JSON| Express
    Express --> Auth
    Express --> AdminAPI
    Express --> DoctorAPI
    Express --> PatientAPI
    Express --> AppointmentAPI
    Express --> PrescriptionAPI
    Express --> VitalsAPI

    AdminAPI --> MongoDB
    DoctorAPI --> MongoDB
    PatientAPI --> MongoDB
    AppointmentAPI --> MongoDB
    PrescriptionAPI --> MongoDB
    VitalsAPI --> MongoDB

    PatientAPI --> Mail
    AppointmentAPI --> Mail
    Reminder --> Mail
    PrescriptionAPI --> Cloudinary
    AppointmentAPI --> OpenAI
```

## 4. Data Flow Diagram - Level 0

```mermaid
flowchart TD
    P[Patient] -->|Registration, login, booking requests, vitals requests| S((Book a Doctor System))
    D[Doctor] -->|Login, appointment updates, prescriptions, vitals entries| S
    A[Admin] -->|Admin registration, dashboard requests| S

    S -->|Profiles, schedules, prescriptions, analytics| P
    S -->|Patient details, appointments, prescription history| D
    S -->|System counts and records| A

    S <-->|Create, read, update, delete| DB[(MongoDB Collections)]
    S -->|Emails| E[Email Service]
    S -->|Uploaded images| C[Cloudinary]
```

## 5. Core Process Flow

```mermaid
flowchart LR
    Start([User opens app]) --> Role{User role}

    Role -->|Patient| PatientLogin[Register or login as patient]
    Role -->|Doctor| DoctorLogin[Register or login as doctor]
    Role -->|Admin| AdminLogin[Register or login as admin]

    PatientLogin --> Search[Search doctors]
    Search --> Book[Book appointment]
    Book --> Confirm[Appointment stored]
    Confirm --> Email[Send confirmation email]
    Confirm --> PatientDashboard[Patient dashboard]

    DoctorLogin --> DoctorDashboard[Doctor dashboard]
    DoctorDashboard --> ViewAppointments[View assigned appointments]
    ViewAppointments --> UpdateStatus[Update appointment status]
    ViewAppointments --> AddPrescription[Add prescription]
    ViewAppointments --> AddVitals[Log patient vitals]

    AdminLogin --> AdminDashboard[Admin dashboard]
    AdminDashboard --> Counts[View doctors, patients, appointments]
    AdminDashboard --> ManageRecords[Manage doctors and patients]
```

## 6. Appointment Booking Sequence

```mermaid
sequenceDiagram
    actor Patient
    participant Frontend as React Frontend
    participant API as Express Appointment API
    participant Auth as JWT Middleware
    participant DB as MongoDB
    participant Mail as Nodemailer

    Patient->>Frontend: Select doctor and appointment date
    Frontend->>API: POST /appointment-api/book
    API->>Auth: Verify bearer token
    Auth-->>API: Attach user role and user id
    API->>DB: Find patient by patientId
    API->>DB: Find doctor by doctorId
    API->>DB: Create appointment
    API->>Mail: Send confirmation email
    API-->>Frontend: 201 Appointment booked
    Frontend-->>Patient: Show booking confirmation
```

## 7. Prescription Upload Sequence

```mermaid
sequenceDiagram
    actor Doctor
    participant Frontend as React Frontend
    participant API as Prescription API
    participant Upload as Multer
    participant Cloud as Cloudinary
    participant DB as MongoDB

    Doctor->>Frontend: Enter prescription or upload image
    Frontend->>API: POST /prescription-api/upload-image
    API->>Upload: Parse prescriptionImage file
    Upload-->>API: Temporary local file
    API->>Cloud: Upload image
    Cloud-->>API: Secure URL and metadata
    API-->>Frontend: Uploaded image URL
    Frontend->>API: POST /prescription-api/add
    API->>DB: Store prescription data
    API-->>Frontend: Prescription created
```

## 8. Entity Relationship Diagram

```mermaid
erDiagram
    ADMIN {
        ObjectId _id
        string name
        string email
        string password
        datetime createdAt
        datetime updatedAt
    }

    DOCTOR {
        ObjectId _id
        string name
        string email
        string password
        string specialization
        number experience
        string qualification
        number consultationFee
        string profileImage
        datetime createdAt
        datetime updatedAt
    }

    PATIENT {
        ObjectId _id
        string name
        string email
        string password
        number age
        string gender
        string bloodGroup
        string phone
        string address
        datetime createdAt
        datetime updatedAt
    }

    APPOINTMENT {
        ObjectId _id
        ObjectId patientId
        ObjectId doctorId
        datetime appointmentDate
        string symptoms
        string status
        ObjectId prescriptionId
        boolean reminderSent
        datetime createdAt
        datetime updatedAt
    }

    PRESCRIPTION {
        ObjectId _id
        ObjectId patientId
        ObjectId doctorId
        number age
        string gender
        datetime prescriptionDate
        string notes
        string handwrittenImageUrl
        string ocrExtractedText
        datetime createdAt
        datetime updatedAt
    }

    VITALS {
        ObjectId _id
        ObjectId patientId
        datetime date
        string bloodPressure
        number heartRate
        number sugarLevel
        number weight
        number temperature
        datetime createdAt
        datetime updatedAt
    }

    PATIENT ||--o{ APPOINTMENT : books
    DOCTOR ||--o{ APPOINTMENT : attends
    PATIENT ||--o{ PRESCRIPTION : receives
    DOCTOR ||--o{ PRESCRIPTION : writes
    PATIENT ||--o{ VITALS : has
    APPOINTMENT ||--o| PRESCRIPTION : links
```

## 9. Use Case Diagram

```mermaid
flowchart LR
    Patient((Patient))
    Doctor((Doctor))
    Admin((Admin))

    subgraph UseCases["System Use Cases"]
        UC1[Register account]
        UC2[Login]
        UC3[Search doctors]
        UC4[Book appointment]
        UC5[View appointments]
        UC6[Manage profile]
        UC7[Add prescription]
        UC8[Track vitals]
        UC9[View dashboard analytics]
        UC10[Manage doctor and patient records]
        UC11[Use symptom checker]
    end

    Patient --> UC1
    Patient --> UC2
    Patient --> UC3
    Patient --> UC4
    Patient --> UC5
    Patient --> UC6
    Patient --> UC8
    Patient --> UC11

    Doctor --> UC1
    Doctor --> UC2
    Doctor --> UC5
    Doctor --> UC6
    Doctor --> UC7
    Doctor --> UC8

    Admin --> UC1
    Admin --> UC2
    Admin --> UC9
    Admin --> UC10
```

## 10. Functional Requirements

| ID | Requirement | Main Users | Implementation Area |
|---|---|---|---|
| FR-1 | Register users by role | Admin, Doctor, Patient | `/admin-api/register`, `/doctor-api/register`, `/patient-api/register` |
| FR-2 | Authenticate users | Admin, Doctor, Patient | `/auth/login`, JWT |
| FR-3 | Search and view doctors | Patient, Admin | `/doctor-api/doctors`, `/doctor-api/search/:key` |
| FR-4 | Book appointments | Patient | `/appointment-api/book` |
| FR-5 | Manage appointment status | Doctor, Admin | `/appointment-api/update-status/:id` |
| FR-6 | View appointment lists | Patient, Doctor, Admin | `/appointment-api`, `/appointment-api/patient/:patientId`, `/appointment-api/doctor/:doctorId` |
| FR-7 | Create and view prescriptions | Doctor, Patient, Admin | `/prescription-api/add`, `/prescription-api/patient/:patientId`, `/prescription-api/all` |
| FR-8 | Upload handwritten prescription images | Doctor | `/prescription-api/upload-image` |
| FR-9 | Track patient vitals | Doctor, Patient | `/vitals-api/add`, `/vitals-api/patient/:patientId` |
| FR-10 | View admin dashboard counts | Admin | `/admin-api/dashboard` |
| FR-11 | Send notifications | Patient | Nodemailer registration and appointment emails |
| FR-12 | Recommend specialty from symptoms | Patient | `/appointment-api/symptom-check` |

## 11. Non-Functional Requirements

| ID | Requirement | Design Response |
|---|---|---|
| NFR-1 | Security | Passwords are hashed with bcryptjs and protected routes use JWT middleware. |
| NFR-2 | Usability | Role-based dashboards separate patient, doctor, and admin workflows. |
| NFR-3 | Reliability | Appointment records are persisted in MongoDB and reminders track `reminderSent`. |
| NFR-4 | Performance | MongoDB queries use direct collection access and sorted appointment/vitals reads. |
| NFR-5 | Scalability | MongoDB and Cloudinary support growing records and uploaded files. |
| NFR-6 | Compatibility | React and Tailwind CSS support responsive browser-based access. |
| NFR-7 | Maintainability | Backend APIs are split by domain: admin, auth, doctor, patient, appointment, prescription, and vitals. |
| NFR-8 | Observability | Backend logs database connection, invalid paths, duplicate keys, validation failures, and email failures. |

## 12. API Reference

Base backend URL:

```text
http://localhost:5000
```

Protected routes require:

```text
Authorization: Bearer <jwt-token>
```

### Authentication

| Method | Endpoint | Purpose |
|---|---|---|
| POST | `/auth/login` | Login as admin, doctor, or patient. |
| GET | `/auth/verify` | Verify authorization status. |

### Admin

| Method | Endpoint | Purpose |
|---|---|---|
| POST | `/admin-api/register` | Register admin. |
| GET | `/admin-api/dashboard` | Return counts for doctors, patients, and appointments. |

### Doctor

| Method | Endpoint | Purpose |
|---|---|---|
| POST | `/doctor-api/register` | Register doctor. |
| GET | `/doctor-api/doctors` | List all doctors. |
| GET | `/doctor-api/doctor/:id` | Get doctor by ID. |
| PUT | `/doctor-api/update-doctor/:id` | Update doctor details. |
| DELETE | `/doctor-api/delete-doctor/:id` | Delete doctor. |
| GET | `/doctor-api/search/:key` | Search doctors by name or specialization. |

### Patient

| Method | Endpoint | Purpose |
|---|---|---|
| POST | `/patient-api/register` | Register patient and send welcome email. |
| GET | `/patient-api/patients` | List all patients. |
| GET | `/patient-api/patient/:id` | Get patient by ID. |
| PUT | `/patient-api/update-patient/:id` | Update patient details. |
| DELETE | `/patient-api/delete-patient/:id` | Delete patient. |
| GET | `/patient-api/search/:key` | Search patients by name. |

### Appointment

| Method | Endpoint | Purpose |
|---|---|---|
| POST | `/appointment-api/book` | Book an appointment. |
| GET | `/appointment-api/` | List all appointments. |
| GET | `/appointment-api/:id` | Get appointment by ID. |
| PUT | `/appointment-api/update-status/:id` | Update appointment status or details. |
| DELETE | `/appointment-api/delete/:id` | Delete appointment. |
| GET | `/appointment-api/search/:status` | Filter appointments by status. |
| GET | `/appointment-api/doctor/:doctorId` | List appointments for a doctor. |
| GET | `/appointment-api/patient/:patientId` | List appointments for a patient. |
| GET | `/appointment-api/calendar/events` | Return calendar-ready appointment events. |
| POST | `/appointment-api/symptom-check` | Analyze symptoms and recommend specialty/doctors. |

### Prescription

| Method | Endpoint | Purpose |
|---|---|---|
| POST | `/prescription-api/add` | Create prescription. |
| POST | `/prescription-api/upload-image` | Upload handwritten prescription image to Cloudinary. |
| GET | `/prescription-api/patient/:patientId` | List prescriptions for a patient. |
| GET | `/prescription-api/doctor/:doctorId` | List prescriptions written by a doctor. |
| GET | `/prescription-api/all` | List all prescriptions. |

### Vitals

| Method | Endpoint | Purpose |
|---|---|---|
| POST | `/vitals-api/add` | Add vitals record. |
| GET | `/vitals-api/patient/:patientId` | Get patient vitals history. |
| GET | `/vitals-api/check-eligibility/:patientId` | Check whether patient has a completed appointment. |
| DELETE | `/vitals-api/:id` | Delete vitals record. |

## 13. Database Collections

| Collection | Purpose | Key Relationships |
|---|---|---|
| `admins` | Stores admin users. | Independent user role collection. |
| `doctors` | Stores doctor account and profile data. | Referenced by appointments and prescriptions. |
| `patients` | Stores patient account, profile, and medical history. | Referenced by appointments, prescriptions, and vitals. |
| `appointments` | Stores patient-doctor appointment records. | References patient, doctor, and optionally prescription. |
| `prescriptions` | Stores medicines, notes, OCR text, and uploaded image URL. | References patient and doctor. |
| `vitals` | Stores patient health measurements over time. | References patient. |

## 14. Role Responsibilities

| Role | Responsibilities |
|---|---|
| Patient | Register, login, search doctors, book appointments, view appointments, view prescriptions, track vitals, use symptom checker. |
| Doctor | Register, login, maintain profile, view appointments, update appointment workflow, write prescriptions, upload prescription images, log vitals. |
| Admin | Register, login, view dashboard counts, manage doctors and patients, inspect platform activity. |

## 15. Validation and Error Handling

The backend includes common error handling for:

| Error Type | Response Behavior |
|---|---|
| Duplicate email or key | Returns HTTP 409 with the duplicated field. |
| Mongoose validation failure | Returns HTTP 400 with validation details. |
| Invalid MongoDB ObjectId | Returns HTTP 400. |
| Invalid JWT | Returns HTTP 401. |
| Expired JWT | Returns HTTP 401. |
| Unknown route | Returns HTTP 404 with invalid path message. |
| Unexpected server failure | Returns HTTP 500 with server-side error message. |

## 16. Testing Checklist

| Area | Test Case | Expected Result |
|---|---|---|
| Registration | Register patient with unique email. | Patient is created and welcome email is attempted. |
| Registration | Register duplicate doctor email. | API returns 409 conflict. |
| Login | Login with valid credentials. | API returns JWT, user role, and user object. |
| Login | Login with wrong password. | API returns 401 invalid password. |
| Appointment | Book with valid patient and doctor IDs. | Appointment is created and confirmation email is attempted. |
| Appointment | Fetch doctor appointments. | Appointments are sorted by date. |
| Appointment | Update status to Completed. | Appointment status changes and vitals eligibility can become true. |
| Prescription | Add prescription for patient. | Prescription is stored and retrievable by patient and doctor. |
| Prescription Upload | Upload image with `prescriptionImage`. | Cloudinary URL is returned. |
| Vitals | Add vitals for patient. | Vitals record is created and shown in patient history. |
| Symptom Checker | Submit symptoms as patient with OpenAI key configured. | Recommended specialty, precautions, and doctors are returned. |
| Authorization | Call protected route without JWT. | Request is rejected by token middleware. |

## 17. Deployment Notes

| Component | Deployment Requirement |
|---|---|
| Frontend | Build with Vite and configure `VITE_API_URL` to point at backend. |
| Backend | Configure `PORT`, `DB_URL`, `JWT_SECRET`, email credentials, Cloudinary credentials, and optional OpenAI key. |
| Database | Use MongoDB local instance for development or MongoDB Atlas for cloud deployment. |
| File Storage | Use Cloudinary for uploaded prescription/profile media. |
| Email | Use Gmail app password or a transactional SMTP provider for reliable delivery. |

## 18. Suggested Improvements

| Improvement | Reason |
|---|---|
| Add role authorization middleware | Current protected routes verify JWT, but more explicit per-role authorization would reduce accidental access. |
| Add request validation schemas | Central validation with Zod/Joi/Yup would make API errors more consistent. |
| Add appointment conflict checks | Prevent double-booking for the same doctor and time slot. |
| Add indexes | Index `email`, `doctorId`, `patientId`, `appointmentDate`, and `status` for faster searches. |
| Add automated tests | API integration tests would protect core workflows. |
| Store refresh tokens securely | Improves authentication lifecycle for longer sessions. |
| Normalize uploaded document records | A dedicated document collection would make reports and prescription images easier to manage. |

