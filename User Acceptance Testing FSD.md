# User Acceptance Testing (UAT) Template

### Project Overview:
**Project Name:** Book a Doctor — Healthcare Booking System

**Project Description:** 
Book a Doctor is a full-stack healthcare booking system with role-based dashboards for Admins, Doctors, and Patients. Features include secure JWT authentication, appointment scheduling, secure document uploads (reports/prescriptions), admin doctor approval workflows, and responsive design using Tailwind CSS.

**Project Version:** 1.0

**Testing Period:** 15 June 2026 to 18 June 2026

### Testing Scope:
**Features Tested**
* Role-based Registration and Login
* Admin Verification & Approval of Doctors
* Doctor Search and Profile Viewing
* Appointment Booking
* Secure Document Upload (Reports & Prescriptions)
* Patient Vitals Tracking
* Automated Email Notifications
* System Analytics Dashboard

**User Stories Tested**
* Patient can register, login, securely upload reports, and book an appointment.
* Doctor can view appointments and upload digital prescriptions.
* Admin can approve newly registered doctors and view analytics.
* Patient receives email reminder for booking.

### Testing Environment:
URL/Location: http://localhost:5173
Credentials: [testadmin@bookadoctor.com / testpass123]

### Test Cases:

| Test Case ID | Test Scenario | Test Steps | Expected Result | Actual Result | Pass/Fail |
| :--- | :--- | :--- | :--- | :--- | :--- |
| TC-001 | Patient Registration | Enter details and click Register | User account created and logged in | Account created successfully | Pass |
| TC-002 | Doctor Registration | Register as doctor, await admin approval | Account created, login disabled until approved | Flow works as expected | Pass |
| TC-003 | Admin Approves Doctor | Admin logs in, clicks Approve on pending doctor | Doctor status becomes active | Doctor is approved | Pass |
| TC-004 | Book Appointment | Patient selects approved Doctor, picks date | Appointment added to schedule | Appointment saved successfully | Pass |
| TC-005 | Document Upload | Patient uploads a PDF medical report | Report saved to Cloudinary and visible on profile | File uploaded | Pass |
| TC-006 | Add Prescription | Doctor uploads a digital prescription on appointment | Prescription form opens and saves securely | Form saves successfully | Pass |
| TC-007 | Email Notification | Check email after booking appointment | Booking confirmation email received | Email received | Pass |
| TC-008 | View Analytics | Admin navigates to Dashboard | Charts load with current system stats | Charts displayed accurately | Pass |

### Bug Tracking:

| Bug ID | Bug Description | Steps to Reproduce | Severity | Status | Additional Feedback |
| :--- | :--- | :--- | :--- | :--- | :--- |
| BG-001 | PDF upload failing | Try to upload .pdf on Patient profile | Medium | Closed | Cloudinary Multer config updated |
| BG-002 | Unapproved doctors visible | Login as Patient, search doctors | High | Closed | Fixed API to filter out unapproved doctors |
| BG-003 | Double booking possible | Book appointment at exact same slot twice | High | Closed | Added backend validation to check existing slots |

**Sign-off:**
Tester Name: ATP Group QA
Date: 18 June 2026
