# 🚀 Application Startup Guide

## ✅ Status Summary

- **Backend**: ✅ Running and fully functional (all endpoints tested)
- **Frontend**: ✅ Ready to run (requires Developer Mode on Windows)
- **Database**: ✅ SQLite (dev) / Postgres Supabase (production)

---

## 📋 Prerequisites

### Backend
- Python 3.10+
- Installed packages: `pip install -r Backend/requirements.txt`

### Frontend
- Flutter 3.0+ with Windows support
- Android Studio or Xcode (for other platforms)

---

## 🎯 Quick Start

### 1️⃣ Start Backend Server

```bash
cd Backend
python -m uvicorn app.main:app --host 127.0.0.1 --port 8001 --reload
```

**Output should show:**
```
INFO:     Uvicorn running on http://127.0.0.1:8001 (Press CTRL+C to quit)
INFO:     Application startup complete.
```

✅ **Backend is already running on http://127.0.0.1:8001**

### 2️⃣ Start Frontend (Flutter)

#### For Windows:
```bash
# Enable Developer Mode first (one-time setup)
# Run: start ms-settings:developers
# Turn ON "Developer Mode"

cd Frontend
flutter run -d windows
```

#### For Web:
```bash
cd Frontend
flutter run -d chrome
```

#### For Android:
```bash
cd Frontend
flutter run -d android
```

---

## 🔍 Verify Backend Endpoints

Once the backend is running, test these endpoints in a browser or with curl:

### Health Check
```
GET http://127.0.0.1:8001/health
```
**Expected Response**: `{"status":"ok"}`

### Sign Up
```bash
curl -X POST http://127.0.0.1:8001/auth/signup \
  -H "Content-Type: application/json" \
  -d '{
    "display_name": "Test User",
    "email": "test@example.com",
    "password": "pass123",
    "role": "student"
  }'
```

### Log In
```bash
curl -X POST http://127.0.0.1:8001/auth/login \
  -H "Content-Type: application/json" \
  -d '{
    "display_name": "",
    "email": "test@example.com",
    "password": "pass123",
    "role": "student"
  }'
```

### Get Current User
```bash
curl -X GET http://127.0.0.1:8001/auth/me \
  -H "Authorization: Bearer <TOKEN_FROM_LOGIN>"
```

### Ask AI
```bash
curl -X POST http://127.0.0.1:8001/ai/ask \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer <TOKEN>" \
  -d '{
    "prompt": "What is machine learning?"
  }'
```

### Create Chat Room
```bash
curl -X POST http://127.0.0.1:8001/chat/ \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer <TOKEN>" \
  -d '{
    "title": "Course Discussion"
  }'
```

### Admin AI Usage Dashboard
```bash
curl -X GET http://127.0.0.1:8001/admin/ai/usage \
  -H "Authorization: Bearer <ADMIN_TOKEN>"
```

---

## 📱 Frontend Features

### Login/Sign Up Flow
1. **Sign In Screen** - Enter email, password, and role (student/teacher)
2. **Role Selection** - Select user role after signup
3. **Courses** - View and manage courses
4. **AI Assistant** - Ask questions and get AI-powered responses
5. **Chat Rooms** - Real-time course discussions
6. **Admin Dashboard** - View AI usage statistics (admin only)

---

## 🔧 Environment Configuration

### Backend (.env)
```
SECRET_KEY=devsecret
DATABASE_URL=sqlite:///./dev.db
# For Supabase integration (production):
# SUPABASE_URL=https://your-project.supabase.co
# SUPABASE_KEY=your-anon-key
```

### Frontend (API Configuration)
Edit `lib/core/api.dart`:
```dart
static const String baseUrl = 'http://127.0.0.1:8001';  // ✅ Already configured!
```

---

## 🧪 Run Automated Tests

### Backend Unit & Integration Tests
```bash
cd Backend
pytest tests/ -v
```

### Flutter Widget Tests
```bash
cd Frontend
flutter test
```

### E2E Smoke Test
```bash
cd Backend
python scripts/e2e_smoke.py
```

---

## 📊 API Endpoints Summary

| Method | Endpoint | Auth | Purpose |
|--------|----------|------|---------|
| POST | `/auth/signup` | ❌ | Register new user |
| POST | `/auth/login` | ❌ | User login |
| GET | `/auth/me` | ✅ | Get current user |
| POST | `/ai/ask` | ✅ | Ask AI a question |
| GET | `/ai/summarize` | ✅ | Summarize text |
| POST | `/chat/` | ✅ | Create chat room |
| GET | `/chat/{room_id}/messages` | ✅ | Get room messages |
| POST | `/chat/{room_id}/messages` | ✅ | Post message |
| GET | `/admin/ai/usage` | ✅ Admin | View AI usage stats |

---

## 🐛 Troubleshooting

### Flutter Windows Error: "symlink support"
**Solution**: Enable Developer Mode
```
1. Press Win + I (Settings)
2. Go to System > Developer options
3. Turn ON "Developer Mode"
4. Restart your computer
```

### Backend Port Already in Use
```bash
# Change port in startup command:
python -m uvicorn app.main:app --host 127.0.0.1 --port 8002
```

### Flutter Connection Refused
**Ensure backend is running on port 8001**
```bash
# Verify backend is up:
curl http://127.0.0.1:8001/health
```

### Database Locked
```bash
# Delete the dev database and restart:
cd Backend
rm dev.db  # or: Remove-Item dev.db -Force (PowerShell)
python -m uvicorn app.main:app --host 127.0.0.1 --port 8001
```

---

## ✨ Key Features Implemented

- ✅ User authentication (signup/login/role-based access)
- ✅ AI integration (Groq/Cohere placeholders - ready for keys)
- ✅ Per-user rate limiting (daily quota)
- ✅ Chat rooms with real-time messages
- ✅ Admin dashboard for AI usage monitoring
- ✅ Course management (basic structure)
- ✅ Meeting scheduler (basic structure)
- ✅ All endpoints tested and verified

---

## 🚢 Deployment

### Production Steps
1. Use Supabase Postgres instead of SQLite
2. Add real API keys for Groq/Cohere
3. Configure CORS for your domain
4. Set up CI/CD (GitHub Actions configured)
5. Deploy backend to Vercel/Railway/PythonAnywhere
6. Deploy Flutter to Google Play Store / App Store / Web

---

## 📞 Support

All core functionality is implemented and tested. 
Use the smoke test script to verify everything is working.
