# Project Design Phase
## Solution Architecture

### Technical Architecture Diagram

```mermaid
graph LR
    subgraph CLIENT
        Browser["🌐 Browser / PWA"]
        React["⚛️ React + Tailwind CSS"]
        Browser -->|HTTPS REST| React
    end

    subgraph API_LAYER
        API["🚪 Express API Gateway"]
        Auth["🔐 JWT Middleware"]
        API --> Auth
        React --> API
    end

    subgraph SERVICES
        AdminAPI["🛠️ Admin Service"]
        DoctorAPI["👨‍⚕️ Doctor Service"]
        PatientAPI["👥 Patient Service"]
        AppointmentAPI["📅 Appointment Service"]
        DocumentAPI["📄 Document Service"]
        API --> AdminAPI
        API --> DoctorAPI
        API --> PatientAPI
        API --> AppointmentAPI
        API --> DocumentAPI
    end

    subgraph DATA
        MongoDB["🗄️ MongoDB Atlas"]
    end

    subgraph EXTERNAL
        Email["📧 Nodemailer"]
        Cloud["☁️ Cloudinary"]
        Scheduler["⏰ Node-Cron"]
    end

    AppointmentAPI -->|booking notifications| Email
    DocumentAPI -->|file uploads| Cloud
    AppointmentAPI -->|scheduled reminders| Scheduler

    AdminAPI <--> MongoDB
    DoctorAPI <--> MongoDB
    PatientAPI <--> MongoDB
    AppointmentAPI <--> MongoDB
    DocumentAPI <--> MongoDB
```
