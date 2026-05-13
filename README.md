# 📚 Limkokwing Library Management API

**Course:** PROG315 – Object-Oriented Programming 2  
**Assignment:** Basic API structure with open-software  
**Semester:** 04 | March 2026 – July 2026  
**University:** Limkokwing University of Creative Technology – Sierra Leone  

---

## 📌 Project Description

A RESTful Library Management API built with **Python FastAPI**. This system allows Limkokwing library users to search for books, borrow and return them, and track overdue fines — all through a clean, asynchronous API.

---

## ⚙️ Tech Stack

- Python 3.11+
- FastAPI
- Uvicorn (ASGI server)
- Pydantic (data validation & type annotations)
- asyncio (concurrent request handling)

---

## 🚀 Getting Started

### 1. Install dependencies
```bash
pip install fastapi uvicorn
```

### 2. Run the server
```bash
uvicorn main:app --reload
```

### 3. Open interactive docs
```
http://127.0.0.1:8000/docs
```

---

## 📡 API Endpoints

| Method | Endpoint   | Description                        |
|--------|------------|------------------------------------|
| GET    | `/books`   | Search books by title/author/category |
| POST   | `/borrow`  | Borrow an available book           |
| POST   | `/return`  | Return a book (auto fine calc)     |
| GET    | `/overdue` | View all overdue books and fines   |

---

## 🔁 Async Demo

Run the standalone async simulation:
```bash
python main.py
```
This simulates 4 users trying to borrow books at the same time.

---

## 📁 Project Structure

```
library_api/
├── main.py        # FastAPI application
├── README.md      # Project documentation
└── .gitignore     # Git ignore rules
```

---

## 🌍 SDG Alignment

This project aligns with **SDG 4 – Quality Education** by digitising library access and making educational resources more accessible to students and staff.

---

## 👤 Author

Student – Limkokwing University Sierra Leone  
Module Examiner: Amandus Benjamin Coker
