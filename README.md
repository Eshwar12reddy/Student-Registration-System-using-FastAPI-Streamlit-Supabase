# 🎓 Student Registration System

**A Full-Stack Student Registration Application built with FastAPI, Streamlit, and Supabase.**

---

## 📌 Introduction

The **Student Registration System** is a lightweight full-stack application that demonstrates how to build and integrate a modern web application using Python technologies.

The project enables users to register student details through an interactive Streamlit interface. The data is processed by a FastAPI REST API, validated using Pydantic, and securely stored in a Supabase cloud database.

This project highlights backend API development, frontend integration, cloud database connectivity, and RESTful communication.

---

## ✨ Key Features

* RESTful API developed using FastAPI
* Interactive user interface with Streamlit
* Cloud database integration using Supabase
* Input validation with Pydantic
* Real-time student registration
* JSON-based API responses
* Simple and modular project architecture
* Beginner-friendly and easy to extend

---

## 🛠 Tech Stack

| Technology | Description           |
| ---------- | --------------------- |
| Python     | Programming Language  |
| FastAPI    | Backend API Framework |
| Streamlit  | Frontend Framework    |
| Supabase   | Cloud Database        |
| Pydantic   | Data Validation       |
| Requests   | API Communication     |

---

## 🏗 System Workflow

```text
User
   │
   ▼
Streamlit Frontend
   │
HTTP POST Request
   │
   ▼
FastAPI Backend
   │
Request Validation
   │
   ▼
Supabase Database
   │
Store Student Record
   │
   ▼
JSON Response
   │
   ▼
Streamlit Interface
```

---

## 📂 Project Structure

```text
Student-Registration-System/
│
├── backend/
│   └── app.py
│
├── frontend/
│   └── app.py
│
├── requirements.txt
├── README.md
└── .gitignore
```

---

## 🚀 Getting Started

### Clone the Repository

```bash
git clone https://github.com/Eshwar12reddy/Student-Registration-System-using-FastAPI-Streamlit-Supabase.git
```

### Navigate to the Project Directory

```bash
cd Student-Registration-System-using-FastAPI-Streamlit-Supabase
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

---

## ▶️ Running the Application

### Start the FastAPI Backend

```bash
uvicorn app:app --reload
```

Backend URL:

```text
http://127.0.0.1:8000
```

API Documentation:

```text
http://127.0.0.1:8000/docs
```

---

### Start the Streamlit Frontend

```bash
streamlit run app.py
```

---

## 📡 API Endpoint

### Register Student

| Method | Endpoint   | Description            |
| ------ | ---------- | ---------------------- |
| POST   | `/student` | Register a new student |

### Sample Request

```json
{
    "name": "John",
    "age": 22,
    "department": "AI&DS"
}
```

### Sample Response

```json
{
    "success": true,
    "data": [
        {
            "name": "John",
            "age": 22,
            "department": "AI&DS"
        }
    ]
}
```

---

## 📚 Learning Outcomes

This project demonstrates:

* Building REST APIs with FastAPI
* Developing interactive web applications using Streamlit
* Integrating Supabase as a cloud database
* Validating user input using Pydantic
* Sending HTTP requests between frontend and backend
* Structuring a full-stack Python application

---

## 🔮 Future Enhancements

* Student Login & Authentication
* Update Student Records
* Delete Student Records
* Search & Filter Functionality
* Dashboard & Analytics
* Docker Containerization
* Cloud Deployment
* Environment Variable Configuration

---

## 🤝 Contributing

Contributions are welcome.

If you'd like to improve this project, feel free to fork the repository, create a feature branch, and submit a pull request.

---

## 📄 License

This project is licensed under the MIT License.

---

## 👨‍💻 Author

**P. Manikanteswara Reddy**

**Aspiring AI & Data Science Engineer | Python Developer | FastAPI | Streamlit | Supabase**

---

## ⭐ Support

If you found this project useful, please consider **starring ⭐ the repository** and sharing it with others.
