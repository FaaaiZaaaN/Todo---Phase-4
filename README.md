# Todo Application - Phase II

A modern, multi-user, full-stack web application with persistent storage, secure authentication, and a clean REST API.

## Features

- User authentication with Better Auth
- Secure task management (CRUD operations)
- JWT-based authentication for API requests
- Data isolation per user
- Responsive UI built with Next.js

## Tech Stack

- Frontend: Next.js 16+, TypeScript, Tailwind CSS
- Backend: Python FastAPI, SQLModel ORM
- Database: Neon Serverless PostgreSQL
- Authentication: Better Auth

## Setup

### Prerequisites

- Node.js 18+ for frontend
- Python 3.9+ for backend
- PostgreSQL (Neon Serverless)

### Installation

1. Clone the repository
```bash
git clone <repository-url>
cd todo-app
```

2. Install frontend dependencies
```bash
cd frontend
npm install
```

3. Install backend dependencies
```bash
cd ../backend
pip install -r requirements.txt
```

4. Configure environment variables
Create `.env` files in both frontend and backend directories:

**Frontend (.env.local):**
```
NEXT_PUBLIC_BETTER_AUTH_API_KEY=your_api_key
NEXT_PUBLIC_BETTER_AUTH_URL=http://localhost:3000
NEXT_PUBLIC_API_BASE_URL=http://localhost:8000
```

**Backend (.env):**
```
DATABASE_URL=postgresql://username:password@neon-host.region.neon.tech/dbname
JWT_SECRET=your_jwt_secret
```

### Running the Application

**Frontend:**
```bash
cd frontend
npm run dev
```

**Backend:**
```bash
cd backend
uvicorn main:app --reload
```

## API Endpoints

The API follows the pattern: `/api/{user_id}/tasks`

- GET `/api/{user_id}/tasks` - List all tasks for a user
- POST `/api/{user_id}/tasks` - Create a new task
- GET `/api/{user_id}/tasks/{id}` - Get task details
- PUT `/api/{user_id}/tasks/{id}` - Update a task
- DELETE `/api/{user_id}/tasks/{id}` - Delete a task
- PATCH `/api/{user_id}/tasks/{id}/complete` - Toggle completion status

All endpoints require a valid JWT token in the Authorization header: `Authorization: Bearer <token>`

## Security

- All API requests require JWT authentication
- Users can only access their own tasks
- User ID in JWT is verified against the URL parameter