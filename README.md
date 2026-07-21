# 🎓 Student Registration System

A full-stack **Student Registration System** built using **FastAPI, Streamlit, and Supabase**.

This project demonstrates how a Python frontend communicates with a Python backend API and stores data in a cloud PostgreSQL database using Supabase.

## 🚀 Live Demo

### Frontend (Streamlit)
🔗 https://student-registration-system-using-fastapi-app-supabase-gnnrijv.streamlit.app/

### Backend API (FastAPI)
🔗 https://student-registration-system-using.onrender.com


---

## 📌 Project Overview

The Student Registration System allows users to register student details through an interactive Streamlit interface.

The application follows a simple full-stack architecture:

```
Streamlit Frontend
        |
        |
        ↓
FastAPI Backend API
        |
        |
        ↓
Supabase PostgreSQL Database
```

---

## 🛠️ Technologies Used

### Frontend
- Python
- Streamlit
- Requests Library

### Backend
- FastAPI
- Uvicorn
- Pydantic

### Database
- Supabase PostgreSQL

### Deployment
- Streamlit Community Cloud (Frontend)
- Render (Backend)

---

## ✨ Features

✅ Add new student details  
✅ REST API communication  
✅ FastAPI backend integration  
✅ Cloud database storage  
✅ Real-time registration system  
✅ Simple and user-friendly interface  

---

## 📂 Project Structure

```
Student-Registration-System-using-FastAPI-Streamlit-Supabase
│
├── BA
│   └── back.py              # FastAPI Backend
│
├── FR
│   └── app.py               # Streamlit Frontend
│
├── schema.sql               # Database Schema
│
├── requirements.txt         # Python Dependencies
│
├── runtime.txt              # Python Version
│
└── README.md
```

---

## 🔄 API Details

### Add Student

**Endpoint**

```
POST /student
```

**Backend URL**

```
https://student-registration-system-using.onrender.com/student
```

### Request Body

```json
{
    "name": "Mani",
    "age": 21,
    "department": "AI&DS"
}
```

### Response

```json
{
    "success": true,
    "data": [
        {
            "name": "Mani",
            "age": 21,
            "department": "AI&DS"
        }
    ]
}
```

---

## ⚙️ Installation and Setup

### Clone Repository

```bash
git clone https://github.com/Eshwar12reddy/Student-Registration-System-using-FastAPI-Streamlit-Supabase.git
```

### Navigate into Project

```bash
cd Student-Registration-System-using-FastAPI-Streamlit-Supabase
```

---

## Backend Setup (FastAPI)

Go to backend folder:

```bash
cd BA
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run FastAPI server:

```bash
uvicorn back:app --reload
```

Backend will start:

```
http://127.0.0.1:8000
```

---

## Frontend Setup (Streamlit)

Open another terminal:

```bash
cd FR
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run Streamlit:

```bash
streamlit run app.py
```

---

## 🗄️ Database Setup

Create a Supabase project.

Create a table:

```
students
```

with columns:

| Column | Type |
|---|---|
| id | bigint |
| name | text |
| age | integer |
| department | text |

---

## 🔐 Environment Variables

For security, Supabase credentials should be stored as environment variables.

Example:

```
SUPABASE_URL=your_supabase_url

SUPABASE_KEY=your_supabase_key
```

---

## 📸 Application Preview

Student Registration Form:

- Enter Student Name
- Select Age
- Choose Department
- Click Register Student

Data will be sent through FastAPI API and stored in Supabase.

---

## 👨‍💻 Author

**P. Manikanteswara Reddy**

AI & Data Science Student

Skills:
- Python
- FastAPI
- Streamlit
- SQL
- Supabase
- Data Analytics

---

## ⭐ If you like this project

Give it a ⭐ on GitHub and feel free to explore the code.
