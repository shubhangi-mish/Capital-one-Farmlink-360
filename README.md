# FarmLink-360 🌾

AI-Powered Agricultural Advisory System with React Frontend and FastAPI Backend.

## 🏗️ Project Structure

```
FarmLink-360/
├── backend/           # FastAPI Backend
│   ├── app/          # Application modules
│   ├── main.py       # FastAPI app
│   ├── run.py        # Server startup
│   └── requirements.txt
├── frontend/          # React Frontend
│   ├── src/          # Source code
│   ├── public/       # Public assets
│   └── package.json  # Dependencies
└── README.md          # This file
```

## 🚀 Quick Start

### Backend (Terminal 1)
```bash
cd backend
pip install -r requirements.txt
python run.py
```
- Runs on: http://localhost:8000
- API docs: http://localhost:8000/docs

### Frontend (Terminal 2)
```bash
cd frontend
npm install
npm start
```
- Runs on: http://localhost:3000

## ✨ Features

- 🌾 **Dashboard**: Farmer profile & weather
- 💧 **Irrigation**: Smart water management
- 🐛 **Pest Control**: Disease identification
- 📊 **Market**: Price optimization
- 💳 **Credit**: Loan assistance

## 🛠️ Tech Stack

- **Backend**: FastAPI, SQLAlchemy, Python
- **Frontend**: React 18, Material-UI, React Router
- **Database**: SQLite
- **AI**: Machine Learning models for agriculture

## 📚 Documentation

- [Backend README](backend/README.md)
- [Frontend README](frontend/README.md)
- [API Documentation](http://localhost:8000/docs) (when running)
