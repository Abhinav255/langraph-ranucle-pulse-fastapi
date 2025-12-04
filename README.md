# HRMS Chatbot Backend

Production-grade FastAPI backend for HRMS Chatbot system using LangChain tools, LangGraph workflow routing, and LangSmith tracing with LangGraph Studio integration.

## Architecture Overview

```
┌─────────────────┐    ┌──────────────────┐    ┌─────────────────┐
│   Frontend      │    │   FastAPI        │    │   MongoDB       │
│   (React/Vue)   │◄──►│   Backend        │◄──►│   Database      │
└─────────────────┘    └──────────────────┘    └─────────────────┘
                              │
                              ▼
                       ┌──────────────────┐
                       │   LangChain      │
                       │   + LangGraph    │
                       │   Workflows      │
                       └──────────────────┘
                              │
                              ▼
                       ┌──────────────────┐
                       │   HRMS Tools     │
                       │   (Leave, Att.)  │
                       └──────────────────┘
```

## Features

- **JWT Authentication** with HttpOnly cookies
- **Role-based LangGraph workflows** (employee, manager, hr, admin)
- **LangChain Tools** for HRMS operations
- **LangSmith Integration** for tracing and monitoring
- **LangGraph Studio** for visual workflow development
- **MongoDB** with async motor driver
- **Production-ready** error handling and logging
- **Comprehensive testing** suite

## Quick Start

### 1. Setup Virtual Environment

```bash
# Create virtual environment
python -m venv venv

# Activate (Windows)
source venv/Scripts/activate
# or
venv\Scripts\activate


# Activate (Linux/Mac)
source venv/bin/activate
```

### 2. Install Dependencies

```bash
# Install Python dependencies
pip install -r requirements.txt

# Fix dependency conflicts (if any)
pip install langchain-community==0.2.16

# Install LangGraph CLI for Studio
pip install -U "langgraph-cli[inmem]"
```

### 3. Environment Configuration

```bash
# Copy environment template
cp .env.example .env

# Edit .env with your values
MONGODB_URI="mongodb://localhost:27017/hrms"
SECRET_KEY="your-secret-key-here"
OPENAI_API_KEY="your-openai-api-key"
LANGSMITH_API_KEY="your-langsmith-api-key"
```

### 4. Database Setup

```bash
# Run migrations
python -m app.migrations.migrate_users

# Seed test users
python -m app.migrations.seed_users
```

### 5. Start Server

#### Option 1: Start FastAPI only
```bash
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

#### Option 2: Start with LangGraph Studio
```bash
# Windows
scripts\start_all.bat

# Or start components separately
uvicorn app.main_minimal:app --reload --host 0.0.0.0 --port 8000
python start_studio.py
```

#### LangGraph Studio Access
- Studio UI: http://localhost:8123
- FastAPI: http://localhost:8000

## API Endpoints

### Authentication
- `POST /api/v1/auth/login` - Login with email/password
- `POST /api/v1/auth/logout` - Logout and clear cookie
- `GET /api/v1/auth/me` - Get current user info

### Chat
- `POST /api/v1/chat` - Main chatbot endpoint

## Test Users

| Email | Password | Role |
|-------|----------|------|
| employee@company.com | password123 | employee |
| manager@company.com | password123 | manager |
| hr@company.com | password123 | hr |
| admin@company.com | password123 | admin |

## Usage Example

### 1. Login
```bash
curl -X POST "http://localhost:8000/api/v1/auth/login" \
  -H "Content-Type: application/json" \
  -d '{"email": "employee@company.com", "password": "password123"}' \
  -c cookies.txt
```

### 2. Chat
```bash
curl -X POST "http://localhost:8000/api/v1/chat" \
  -H "Content-Type: application/json" \
  -d '{"message": "What is my leave balance?"}' \
  -b cookies.txt
```

## LangChain Tools

### Employee Tools
- **Apply Leave** - Submit leave applications
- **Get Leave Balance** - Check available leave days
- **Attendance Summary** - View attendance statistics

### Future Tools (Stubs)
- Manager approval workflows
- HR policy management
- Admin system controls

## LangGraph Workflows

The system uses role-based routing:

1. **Role Router** - Determines user role and routes to appropriate workflow
2. **Employee Flow** - Handles employee-specific requests (fully implemented)
3. **Manager Flow** - Manager-specific operations (stub)
4. **HR Flow** - HR representative operations (stub)
5. **Admin Flow** - Administrative operations (stub)

## Development

### Running Tests
```bash
pytest app/tests/ -v
```

### Code Formatting
```bash
# Install pre-commit
pip install pre-commit
pre-commit install

# Run manually
black app/
isort app/
flake8 app/
```

### Project Structure
```
backend/
├── app/
│   ├── main.py              # FastAPI application
│   ├── config.py            # Settings configuration
│   ├── api/v1/              # API endpoints
│   ├── core/                # Core utilities (auth, errors, logging)
│   ├── db/                  # Database client and repositories
│   ├── langchain/           # LangChain configuration
│   ├── tools/               # LangChain tools
│   ├── langgraph/           # LangGraph workflows
│   ├── migrations/          # Database migrations
│   ├── models/              # Pydantic models
│   ├── services/            # Business logic
│   └── tests/               # Test suite
├── requirements.txt         # Python dependencies
├── .env.example            # Environment template
└── README.md               # This file
```

## Security Features

- JWT tokens in HttpOnly cookies
- Password hashing with bcrypt
- CORS configuration
- Input validation with Pydantic
- Structured error handling

## Production Deployment

1. Set secure environment variables
2. Use production MongoDB instance
3. Configure proper CORS origins
4. Set up SSL/TLS certificates
5. Use production WSGI server (gunicorn)

## Documentation & Tools

- **API Documentation (Swagger)**: http://localhost:8000/docs
- **API Documentation (Redoc)**: http://localhost:8000/redoc
- **LangGraph Studio**: http://localhost:8123
- **LangSmith Dashboard**: https://smith.langchain.com (if configured)

## License

MIT License - see LICENSE file for details.