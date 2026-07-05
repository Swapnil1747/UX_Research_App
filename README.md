# UX Research App (Flask)

A simple UX research web application where users:
- Register / log in
- Submit a UX survey (ratings + free-text feedback)
- View their dashboard of submitted surveys
- Generate an AI (Gemini) analysis report for a survey
- View analytics and admin summaries

## Tech Stack
- Python 3.x
- Flask
- Flask-Login
- Flask-SQLAlchemy (SQLite)
- Pandas (CSV export)
- Gemini (via `google-genai` / `google.genai`)

## Features
- **Authentication:** user registration, login, logout
- **Survey submission:** stores platform, metric ratings, and feedback
- **User dashboard:** lists a user’s latest submitted surveys
- **Analytics:** shows counts per platform and distribution of overall ratings; supports CSV export
- **AI report:** sends feedback to Gemini and renders a Markdown analysis report
- **Admin pages:** global counts and latest surveys

## Project Structure (high level)
- `app.py` – Flask app factory + blueprint registration
- `config.py` – configuration (SQLite path, secret key)
- `models/` – `User`, `Survey`, and SQLAlchemy `db`
- `routes/` – blueprints for auth/survey/ai/analytics/admin
- `templates/` – Jinja2 templates
- `utils/ai.py` – Gemini call for feedback analysis

## Setup
### 1) Create and activate a virtual environment
```bash
python -m venv venv
```
Windows (cmd):
```bash
venv\Scripts\activate
```

### 2) Install dependencies
```bash
pip install -r requirements.txt
```

### 3) Configure environment variables
Create a `.env` file in the project root:
```bash
SECRET_KEY=your-secret-key
GEMINI_API_KEY=your-gemini-api-key
```

> Note: `config.py` loads `SECRET_KEY` with a default fallback. `utils/ai.py` requires `GEMINI_API_KEY`.

## Run the app
```bash
python app.py
```
Then open:
- `http://127.0.0.1:5000/`

## Routes
- `GET /` → redirects to login
- `GET/POST /register` → register a new user
- `GET/POST /login` → sign in
- `GET /dashboard` → user dashboard (requires login)
- `GET/POST /survey` → submit a survey (requires login)
- `GET /ai-report/<id>` → Gemini analysis for a survey (requires login)
- `GET /analytics` → analytics page (requires login)
- `GET /export` → CSV export of all surveys (requires login)
- `GET /admin/dashboard` → admin overview (requires login)
- `GET /admin/users` → list users (requires login)
- `GET /admin/surveys` → list surveys (requires login)

## Database
- Uses SQLite located at: `database/database.db`
- Tables are created automatically on startup via `db.create_all()`.

## Notes / Cautions
- The current code registers admin/auth/analytics routes but **does not enforce admin roles** in the route handlers—`@login_required` is the only gate.
- For production, run Flask with a proper WSGI server and set a strong `SECRET_KEY`.

