Hospital Management System – Documentation
>Overview:
1.This project is a console-based Hospital Management System developed using Python and MySQL. It helps manage:
2.Patient registration and status (admitted/discharged)
3.Doctor details
4.Appointment booking
5.Billing system

The system interacts with a MySQL database using the mysql.connector module.

>Technologies Used:
1.Programming Language: Python
2.Database: MySQL
3.Library: mysql.connector

>Database Configuration:
1.Database Connection (dbconnect.py)
2.Establishes connection with MySQL database narsi1
>Provides:
1.db_con_obj → Database connection object
2.cur_obj → Cursor object for executing queries

Patient Module (Patient Class)
>Table: patients
| Column     | Type     | Description            |
| ---------- | -------- | ---------------------- |
| patient_id | INT (PK) | Unique patient ID      |
| name       | VARCHAR  | Patient name           |
| age        | INT      | Patient age            |
| disease    | VARCHAR  | Disease details        |
| admitted   | BOOLEAN  | Admission status (0/1) |


>Methods
1. __init__()
Creates patients table if not exists
2. register(pid, pname, age, disease)
Inserts new patient record
Default: admitted = False
3. admit(pid)
Updates patient status to admitted (1)
4. discharge(pid)
Updates patient status to discharged (0)
5. search(pid)
Fetches and displays patient details

>Doctor Module (Doctor Class)
>Table: doctor1
| Column         | Type     | Description           |
| -------------- | -------- | --------------------- |
| doc_id         | INT (PK) | Doctor ID             |
| name           | VARCHAR  | Doctor name           |
| specialization | VARCHAR  | Doctor specialization |

>Methods
1. __init__()
Creates doctor table
2. add_doctor(did, name, spec)
Inserts doctor details into database

>Appointment Module (Appoinment Class)
>Table: appointment

| Column     | Type     | Description       |
| ---------- | -------- | ----------------- |
| appo_id    | INT (PK) | Appointment ID    |
| patient_id | INT      | Linked patient ID |
| doctor_id  | INT      | Linked doctor ID  |
| date       | VARCHAR  | Appointment date  |
 

>Methods:
1. __init__()
Creates appointment table
2. book(aid, pid, did, date)
Books an appointment

>Billing Function:
bill_generate(pid)

>Checks admission status:
If admitted = 1 → Bill = 1000
If admitted = 0 → Bill = 500
Displays bill amount

>User Interface Flow:
Main Menu
1. Registration
2. Login

>Registration
Enter:
Patient ID
Name
Age
Disease
#Patient is registered

>Login Menu Options:
1. Add Doctor
2. Appointment Booking
3. Admit Patient
4. Discharge Patient
5. Bill Generation
6. Search Patient
7. Exit

>Workflow:
1.User registers as a patient
2.Login to system
3.Add doctors
4.Book appointments
5.Admit/discharge patients
6.Generate bill
7.Search patient details

>Future Improvements:
1.Add input validation
2.Use exception handling (try-except)
3.Implement GUI (Tkinter / Web App)
4.Add foreign key constraints
5.Improve security (password hashing)

>Conclusion:
This project demonstrates:
1.CRUD operations with MySQL
2.Modular Python programming
3.Real-world system design basics
It’s a solid beginner-to-intermediate level project for understanding database-driven applications.