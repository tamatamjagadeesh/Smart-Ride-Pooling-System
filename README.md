# 🚗 RidePool – Smart Ride Matching Platform (Full Stack)

RidePool is a **full-stack ride-sharing web application** designed for university campuses.  
It enables users to create ride requests, find compatible ride matches based on time and route, mutually accept rides, receive notifications, and manage ride lifecycle — all in a secure and scalable manner.

Built using **FastAPI + React**, this project demonstrates **real-world backend logic, frontend integration, and system design**.

---

## 🔥 Key Features

### 👤 Authentication
- Secure user **registration & login**
- Email domain validation (college-only access)
- Session persistence using **localStorage**

### 🚕 Ride Management
- Create ride requests (pickup, drop, date, time)
- Validate ride date (within next 7 days)
- Cancel rides with automatic match invalidation

### 🤝 Intelligent Ride Matching
- Match rides based on:
  - Same pickup & drop location
  - Same date
  - Time window (±1 hour)
- Prevent duplicate matches

### ✅ Mutual Ride Acceptance
- Two-step acceptance flow
- Ride confirmed **only when both users accept**
- Supports reject option

### 🔔 Notifications System
- Notifications on:
  - Ride confirmation
  - Ride cancellation
- Designed for future real-time upgrades (WebSockets)

### 🔐 Protected Routes (Frontend)
- Dashboard accessible only after login
- Auto-redirect to login for unauthorized access

---

## 🏗️ Tech Stack

### Backend
- **FastAPI**
- **SQLAlchemy ORM**
- **SQLite** (easily switchable to PostgreSQL)
- **Pydantic** (data validation)
- **Uvicorn**

### Frontend
- **React (Vite)**
- **React Router DOM**
- **Axios**
- **CSS Modules**

---

## 📂 Project Structure
```
ridepool/
│
├── backend/
│   ├── main.py
│   ├── models.py
│   ├── schemas.py
│   ├── database.py
│   └── security.py
│
├── frontend/
│   ├── src/
│   │   ├── pages/
│   │   │   ├── Login.jsx
│   │   │   ├── Register.jsx
│   │   │   ├── Dashboard.jsx
│   │   │   ├── FindMatches.jsx
│   │   │   └── RideAcceptance.jsx
│   │   ├── api/
│   │   │   └── api.js
│   │   ├── components/
│   │   │   └── ProtectedRoute.jsx
│   │   └── styles/
│   └── package.json
│
└── README.md
```

---

## 🚀 How to Run Locally

### Backend Setup
```bash
cd backend
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
uvicorn main:app --reload
```

📌 **Backend runs at:** `http://127.0.0.1:8000`  
📌 **Swagger Docs:** `http://127.0.0.1:8000/docs`

### Frontend Setup
```bash
cd frontend
npm install
npm run dev
```

📌 **Frontend runs at:** `http://localhost:5173`

---

## 🔄 End-to-End Flow

1. User registers & logs in
2. Creates a ride request
3. Finds matching rides
4. Sends match request
5. Both users accept
6. Ride gets confirmed
7. Notifications sent
8. Ride can be cancelled if needed

---

## 🎯 Design Decisions

- Mutual acceptance ensures user safety
- Separation of concerns between backend & frontend
- Scalable architecture ready for:
  - JWT authentication
  - WebSocket notifications
  - Mobile app integration

---

## 📈 Future Enhancements

- Live chat between matched users
- Gender-based ride preferences
- Real-time notifications (WebSockets)
- Google Maps integration
- Admin dashboard & analytics

---

## 👨‍💻 Author

**Jagadeesh** (VIT Chennai – CSE)  
Passionate about backend systems, APIs, and scalable architectures  
Actively building real-world production-grade projects

---

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

---

## 🤝 Contributing

Contributions, issues, and feature requests are welcome!  
Feel free to check the [issues page](https://github.com/tamatamjagadeesh/Smart-Ride-Pooling-System/issues).

---

## ⭐ Show Your Support

Give a ⭐️ if this project helped you!
