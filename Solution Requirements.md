# Project Design Phase-II
## Solution Requirements (Functional & Non-functional)

### Functional Requirements:

| FR No. | Functional Requirement (Epic) | Sub Requirement (Story / Sub-Task) |
| :--- | :--- | :--- |
| FR-1 | User Registration | Registration through Form for Patients |
| | | Registration through Form for Doctors (Pending Approval) |
| FR-2 | User Authentication | Login using Email and Password with Role Selection |
| | | Logout from Application & clear JWT |
| FR-3 | Appointment Management | View available Approved Doctors |
| | | Search Doctors by Specialization |
| | | Book Appointment |
| | | View Upcoming Appointments |
| FR-4 | Secure Document Upload | Patient can upload Medical Reports |
| | | Doctor can upload Digital Prescriptions |
| | | Export Prescription/Reports to PDF |
| FR-5 | Vitals Tracking | Add Vitals (Doctor) |
| | | Track Vitals History (Patient/Doctor) |
| FR-6 | User Profile | View Profile Information |
| | | Update Profile Details and Photo |
| FR-7 | Admin Operations | Admin Login |
| | | Verify and Approve New Doctors |
| | | View Global System Analytics |

### Non-Functional Requirements:

| NFR No. | Non-Functional Requirement | Description |
| :--- | :--- | :--- |
| NFR-1 | Usability | The application should provide distinct, intuitive, and user-friendly dashboards tailored to Patients, Doctors, and Admins. |
| NFR-2 | Security | User passwords must be hashed with bcryptjs. Authentication must use secure JWT tokens, and routes must be role-protected. Document uploads must be secure. |
| NFR-3 | Reliability | The system should reliably book appointments without double-booking doctors. |
| NFR-4 | Performance | Dashboard analytics, doctor searches, and API responses should load quickly using proper MongoDB indexing. |
| NFR-5 | Availability | The application should be accessible via web browsers with minimal downtime. |
| NFR-6 | Scalability | The system should support an increasing number of patients, document uploads, and appointment records using MongoDB Atlas. |
| NFR-7 | Data Integrity | Patient medical records and prescriptions must remain accurate and immutable once uploaded. |
| NFR-8 | Compatibility | The application must be fully responsive (Tailwind CSS) and work on mobile devices and modern desktop browsers. |
| NFR-9 | Notification | Automated email reminders must be sent reliably using Node-cron and Nodemailer. |
