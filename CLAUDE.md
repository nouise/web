# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

This is a personal portfolio website for Yiping Liu (刘易坪), a PhD candidate and ML researcher. The website showcases research papers, projects, technical blogs, and includes a message board with admin management.

## Architecture

```
nouise/
├── backend/                 # FastAPI backend
│   ├── app/
│   │   ├── api/            # API routes (auth, papers, projects, blogs, messages)
│   │   ├── core/           # Configuration (config.py, database.py)
│   │   ├── models/         # SQLAlchemy ORM models
│   │   └── schemas/        # Pydantic request/response schemas
│   ├── scripts/            # Utility scripts (init_db.py)
│   ├── requirements.txt    # Python dependencies
│   └── nouise.db           # SQLite database
├── frontend/               # Vue 3 frontend
│   ├── src/
│   │   ├── api/           # Axios API client
│   │   ├── router/        # Vue Router configuration
│   │   ├── stores/        # Pinia state management (auth store)
│   │   └── views/         # Page components
│   ├── package.json
│   └── vite.config.js
└── data/                   # Initial JSON data
    ├── papers.json
    ├── projects.json
    └── blogs.json
```

### Technology Stack

**Backend:**
- FastAPI 0.109.0 - Web framework
- SQLAlchemy 2.0.25 - ORM
- SQLite (development) / PostgreSQL (production)
- JWT authentication with python-jose

**Frontend:**
- Vue 3.4.0 with Composition API
- Vite 5.0.11 - Build tool
- Vue Router 4.2.5
- Pinia 2.1.7 - State management
- Element Plus 2.5.4 - UI components

## Common Commands

### Development

```bash
# Start both backend and frontend (Windows)
./start.bat

# Start both backend and frontend (Linux/Mac)
./start.sh

# Manual backend start
cd backend
venv\Scripts\activate  # Windows: venv\Scripts\activate.bat
uvicorn app.main:app --host 127.0.0.1 --port 8000 --reload

# Manual frontend start
cd frontend
npm run dev
```

### Production Build

```bash
# Build frontend
cd frontend
npm run build

# Deploy to production (see DEPLOYMENT.md for full guide)
```

### Database

```bash
# Initialize database (first-time setup)
cd backend
python scripts/init_db.py
```

## Key Features

- **Papers Display**: Research papers with authors, venue, year, abstract, links
- **Projects Showcase**: Portfolio projects with tech stack, features, status
- **Technical Blog**: Blog posts with categories, tags, read time
- **Message Board**: Visitor messages with admin reply capability
- **Admin Panel**: JWT-protected management interface
- **RESTful API**: Auto-generated documentation at `/docs`

## API Endpoints

| Prefix | Routes |
|--------|--------|
| `/api/auth` | Login, logout, token refresh |
| `/api/papers` | CRUD operations for papers |
| `/api/projects` | CRUD operations for projects |
| `/api/blogs` | CRUD operations for blog posts |
| `/api/messages` | Message submission and admin reply |

## Admin Credentials

- Username: `admin`
- Password: `admin123`

Change password immediately after first login.

## Service URLs (Development)

- Frontend: http://localhost:5173
- Backend API: http://127.0.0.1:8000
- Swagger UI: http://127.0.0.1:8000/docs
- ReDoc: http://127.0.0.1:8000/redoc