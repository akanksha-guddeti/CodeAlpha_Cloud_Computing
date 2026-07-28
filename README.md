# ☁️ Data Redundancy Removal System

A Flask-based web application that detects, validates, and removes duplicate records from datasets while ensuring only unique and verified data is stored. The system helps improve database accuracy, reduce redundancy, and maintain data integrity.

---

## 🚀 Features

- 🔍 Detects duplicate records in CSV and Excel files
- ✅ Removes redundant data automatically
- 📊 Displays analysis results:
  - Total Records
  - Duplicate Records
  - Unique Records
  - Duplicate Percentage
- 📁 Upload CSV and XLSX datasets
- 📥 Download cleaned dataset
- 👤 User Registration & Login
- ➕ Add new records with duplicate validation
- ✏️ Edit existing records
- 🗑️ Delete records
- 📈 Pie chart visualization of duplicate analysis
- 🎨 Modern Neon UI with responsive design

---

## 🛠️ Technologies Used

- Python
- Flask
- HTML5
- CSS3
- Bootstrap 5
- SQLite
- SQLAlchemy
- Pandas
- Matplotlib
- Jinja2

---

## 📂 Project Structure

```
Data-Redundancy-System/
│
├── app.py
├── config.py
├── models.py
├── database/
│   └── database.db
├── uploads/
├── static/
│   ├── css/
│   ├── charts/
│   └── images/
├── templates/
│   ├── base.html
│   ├── index.html
│   ├── login.html
│   ├── register.html
│   ├── dashboard.html
│   ├── upload.html
│   ├── add_record.html
│   └── edit_record.html
└── README.md
```

---

## ⚙️ Installation

### Clone the repository

```bash
git clone https://github.com/akanksha-guddeti/CodeAlpha_Cloud_Computing.git
```

### Navigate to the project folder

```bash
cd CodeAlpha_Cloud_Computing
```

### Create a virtual environment

```bash
python -m venv venv
```

### Activate the virtual environment

**Windows**

```bash
venv\Scripts\activate
```

**Linux / macOS**

```bash
source venv/bin/activate
```

### Install dependencies

```bash
pip install -r requirements.txt
```

### Run the application

```bash
python app.py
```

Open your browser and visit:

```
http://127.0.0.1:5000
```

---

## 📷 Project Modules

- Home Page
- User Registration
- User Login
- Dashboard
- Add Record
- Upload Dataset
- Duplicate Detection
- Data Validation
- Duplicate Removal
- Pie Chart Analytics
- Download Cleaned Dataset

---

## 📌 Future Enhancements

- Cloud Database Integration
- AI-based Duplicate Detection
- Email Notifications
- User Roles & Authentication
- Dashboard Analytics
- REST API Support

---

## 🎯 Internship Task Objectives Covered

✔ Identify redundant records

✔ Validate incoming data

✔ Prevent duplicate data insertion

✔ Remove duplicate records from uploaded datasets

✔ Store only unique and verified data

✔ Improve database accuracy and efficiency

---

## 👩‍💻 Developer

**Guddeti Akanksha**

B.Tech – Computer Science (AI & ML)

CodeAlpha Cloud Computing Internship

GitHub: https://github.com/akanksha-guddeti

---

## 📜 License

This project is developed for educational and internship purposes.
