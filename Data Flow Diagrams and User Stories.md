# Project Design Phase-II
## Data Flow Diagram & User Stories

## Data Flow Diagrams

### DFD Level 0 – Book a Doctor System

```mermaid
graph TD
    P((Patient)) -->|Register/Login, Book Appointment, Secure Document Upload| SYS[Book a Doctor System]
    SYS -->|Status Updates, Notifications, Medical Records| P

    D((Doctor)) -->|Login, Manage Profile, Manage Appointments, Upload Prescriptions| SYS
    SYS -->|Patient Details, Appointment Schedules| D

    A((Admin)) -->|Login, Approve Doctors, View System Analytics| SYS
    SYS -->|Dashboard Stats, Pending Approvals| A

    SYS <-->|Read/Write Data| DB[(MongoDB Database)]
```

### Flow Diagram – Core Processes

```mermaid
flowchart LR
    subgraph PATIENT["Patient"]
        P1[Register / Login]
        P2[Search Doctors]
        P3[Book Appointment]
        P4[Upload Medical Reports]
    end

    subgraph SYSTEM["Book a Doctor System"]
        S1[Auth & Profile Service]
        S2[Doctor Search Service]
        S3[Appointment Booking Service]
        S4[Document Upload Service]
        S5[Notification Scheduler]
    end

    subgraph DOCTOR["Doctor"]
        D1[Login / Profile]
        D2[View Appointments]
        D3[Upload Prescription]
    end

    subgraph ADMIN["Admin"]
        A1[Login / Dashboard]
        A2[Approve Doctors]
        A3[View Analytics]
    end

    subgraph DATA["Data Stores"]
        DB[(MongoDB)]
        Cloud[(Cloudinary)]
    end

    P1 -->|credentials| S1
    P2 -->|search query| S2
    P3 -->|booking request| S3
    P4 -->|file upload| S4

    S1 -->|user profile| DB
    S2 -->|doctor listings| DB
    S3 -->|appointment record| DB
    S4 -->|document metadata| DB
    S4 -->|files uploaded| Cloud
    S3 -->|trigger reminders| S5
    S5 -->|send email| P1

    D1 -->|auth| S1
    D2 -->|appointment data| S3
    D3 -->|prescription file| S4

    A1 -->|admin actions| S1
    A2 -->|doctor approval| S1
    A3 -->|analytics query| DB

    style PATIENT fill:#b3e5fc,stroke:#2196f3
    style SYSTEM fill:#c8e6c9,stroke:#4caf50
    style DOCTOR fill:#ffe0b2,stroke:#fb8c00
    style ADMIN fill:#f8bbd0,stroke:#e91e63
    style DATA fill:#e0f7fa,stroke:#00acc1
```
## User Stories

| User Type | Functional Requirement | User Story No | User Story / Task | Acceptance Criteria | Priority |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Patient | Registration | USN-1 | As a patient, I can register using my details to create an account. | Account created in DB with JWT token returned. | High |
| Patient | Appointments | USN-2 | As a patient, I can book an appointment with a specific doctor. | Appointment is saved and doctor receives notification. | High |
| Patient | Document Upload | USN-3 | As a patient, I can securely upload my medical reports. | File securely saved to cloud storage and linked to profile. | High |
| Doctor | Appointments | USN-4 | As a doctor, I can view my daily schedule of appointments. | Dashboard shows list of upcoming patient visits. | High |
| Doctor | Prescriptions | USN-5 | As a doctor, I can upload digital prescriptions for patients. | Prescription is saved and accessible to the patient. | High |
| Admin | Doctor Approval | USN-6 | As an admin, I can verify and approve new doctors. | Doctor profile gets active status and they can log in. | High |
| Admin | Analytics | USN-7 | As an admin, I can view system-wide analytics. | Dashboard shows appointment trends and doctor distributions. | Medium |
