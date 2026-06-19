# Project Design Phase-II
## Technology Stack (Architecture & Stack)

## Technical Architecture

*A typical MERN stack architecture with JWT Authentication, Tailwind CSS for styling, Cloudinary for document uploads, Node-cron for reminders, and Nodemailer for emails.*

### Table-1 : Components

| S.No | Component | Description | Technology |
| :--- | :--- | :--- | :--- |
| 1 | User Interface | Web application for patients, doctors, and administrators | React.js (v19), Vite, Tailwind CSS, Framer Motion |
| 2 | Application Logic-1 | User Authentication and Authorization | Node.js, Express.js, JWT, bcryptjs |
| 3 | Application Logic-2 | Appointment Booking, Secure Document Uploads | Node.js, Express.js |
| 4 | Application Logic-3 | Admin Approvals for Doctors | Node.js, Express.js |
| 5 | Database | Stores users, appointments, prescriptions, vitals, etc. | MongoDB, Mongoose (ODM) |
| 6 | Cloud Database | Cloud-hosted database service | MongoDB Atlas |
| 7 | File Storage | Secure Document Upload (Reports/Prescriptions) | Cloudinary, Multer |
| 8 | Document Generation | Exporting prescriptions to PDF | jsPDF, jsPDF AutoTable |

### Table-2: Application Characteristics

| S.No | Characteristics | Description | Technology |
| :--- | :--- | :--- | :--- |
| 1 | Open-Source Frameworks | Frameworks used in development | React.js, Node.js, Express.js, MongoDB |
| 2 | Security Implementations | Authentication, authorization and password protection | JWT Authentication, Bcrypt Password Hashing, Role-based access control |
| 3 | Scalable Architecture | Architecture separating frontend UI, backend API, and database | React.js (Vite) + Express.js API + MongoDB |
| 4 | Responsive Design | System works seamlessly across devices | Tailwind CSS, Mobile-friendly layouts |
| 5 | Performance | Fast API responses, optimized bundling | Vite build tool, MongoDB Indexing |
