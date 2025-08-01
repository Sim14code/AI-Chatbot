# 💡 AI Recommendation System

A full-stack AI-powered recommendation system built using Django for the backend and React for the frontend. This system allows users to input queries and receive intelligent recommendations powered by web search using Tavily.

---

## 📁 Folder Structure

```
AI_recommendation/
│
├── backend/              # Django backend
│   ├── manage.py
│   ├── backend/          # Django project settings
│   └── tool/        # App containing recommendation logic
│
├── frontend/             # React frontend
│   ├── public/
│   └── src/
│       └── App.js
│
├── .gitignore
├── README.md
```

---

## 🚀 Features

- 🔍 AI-based recommendation using web search
- 🌐 Django REST API backend  
- 🖥️ React frontend with user-friendly UI  
- 🧩 Modular and clean codebase  

---

## 🛠️ Tech Stack

**Frontend:**  
- React.js  
- Axios  

**Backend:**  
- Django  
- Django REST Framework
- Google gen ai
- Python Tavily

**Others:**  
- Python  
- virtualenv  
- Git & GitHub  

---

## 🧪 Local Development Setup

### 1️⃣ Clone the Repository

```bash
git clone https://github.com/Sim14code/AI-Recommendation-System.git
cd AI-Recommendation-System
```

### 2️⃣ Backend Setup

```bash
cd backend
python -m venv .venv
.venv\Scripts\activate          # On Windows
python manage.py migrate
python manage.py runserver
```

- Backend will run at: `http://localhost:8000/`

### 3️⃣ Frontend Setup

```bash
cd ../frontend
npm install
npm start
```

- Frontend will run at: `http://localhost:3000/`

---

## 💡 How It Works

1. User inputs a query on the frontend.  
2. The request is sent to the Django backend via REST API.  
3. Backend processes the query using Gemini 2.5 Flash and Tavily  
4. The response is returned and shown on the frontend.  

---



---

> Built with ❤️ by [Sim14code](https://github.com/Sim14code)
