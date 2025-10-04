## Quick Start Guide

### Prerequisites
- Python 3.12+ (for local setup)
- uv (Python package manager - for local setup)
- Node.js 18+ (for local setup)
- Docker & Docker Compose (for Docker setup)

### Install uv (if not already installed)
```bash
pip install uv
```

## Option 1: Local Development

### Backend Setup
1. Navigate to the backend directory:
   ```bash
   cd backend
   ```

2. Create environment file:
   ```bash
   cp env.example .env
   ```

3. Edit `.env` file and add your Stripe API key:
   ```
   STRIPE_API_KEY=your_stripe_api_key_here
   ```

4. Install dependencies:
   ```bash
   uv sync
   ```

5. Run migrations and start server:
   ```bash
   python manage.py migrate
   python manage.py runserver
   ```

Backend will be available at: http://localhost:8000

### Frontend Setup
1. Navigate to the frontend directory:
   ```bash
   cd frontend
   ```

2. Create environment file:
   ```bash
   cp .env.local.example .env.local
   ```

3. Install dependencies:
   ```bash
   npm install
   ```

4. Start development server:
   ```bash
   npm run dev
   ```

Frontend will be available at: http://localhost:3000

## Option 2: Docker

### Setup Environment Files
1. Create backend environment file:
   ```bash
   cp backend/env.example backend/.env
   ```

2. Edit `backend/.env` and add your Stripe API key:
   ```
   STRIPE_API_KEY=your_stripe_api_key_here
   ```

3. Create frontend environment file:
   ```bash
   cp frontend/.env.local.example frontend/.env.local
   ```

### Start with Docker Compose
```bash
docker-compose up --build
```

This will start both services:
- Backend: http://localhost:8000
- Frontend: http://localhost:3000
