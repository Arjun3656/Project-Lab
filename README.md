# AI Education App - Sample

This workspace contains a minimal working sample:

- Backend: FastAPI (SQLite, JWT auth) — `Backend/`
- Frontend: Flutter app (signup/login, courses list/create) — `Frontend/`

## Backend - run locally (Windows PowerShell)
1. Create virtualenv and activate:
   - python -m venv .venv
   - .\.venv\Scripts\Activate.ps1
2. Install dependencies:
   - pip install -r Backend/requirements.txt
3. Create DB and seed demo teacher:
   - python Backend/seed.py
4. Run server:
   - uvicorn "Backend.app.main:app" --reload --port 8000

API:
- POST /auth/signup {email,password,role} -> returns access_token
- POST /auth/login {email,password} -> returns access_token
- GET /auth/me -> requires Authorization: Bearer <token>
- GET /courses -> list courses
- POST /courses -> create course (teacher only)

## Frontend - run (Flutter)
1. Install Flutter and run `flutter pub get` inside `Frontend/`.
2. Run the app: `flutter run -d windows` or `flutter run -d chrome`.

NOTE: For emulator Android, set API_BASE to http://10.0.2.2:8000 (see `lib/core/api.dart`).

If you want, I can run the backend here to confirm it's working, or create a quick collection of curl commands to test endpoints.
