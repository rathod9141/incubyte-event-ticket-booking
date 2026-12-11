# Evently — Event Ticket Booking System

A full-stack event discovery and ticket booking application built for the Incubyte Software Craftsperson Apprenticeship TDD Kata. It includes JWT authentication, admin-managed events, event search, seat-safe booking, booking cancellation, a responsive React SPA, automated tests, and deployment configuration.

## Technology

- **Backend:** Python 3.12, FastAPI, SQLAlchemy 2, Pydantic v2
- **Database:** SQLite locally; PostgreSQL recommended for production
- **Authentication:** JWT access tokens, bcrypt password hashing, user/admin roles
- **Frontend:** React 19, Vite, Tailwind CSS 3
- **Tests:** Pytest, FastAPI TestClient, Vitest, React Testing Library
- **Deployment:** Render backend + managed PostgreSQL, Vercel frontend

## Features

- Register and log in; protected API routes use bearer JWT tokens.
- Admin-only create, edit, delete and add-seat operations.
- Upcoming event listing and search by text/name/venue/category, date range and price range.
- Ticket booking validates positive integer quantity, event start time and remaining inventory.
- Booking records retain ticket count, booking-time total, timestamp and confirmed/cancelled status.
- A user can view their bookings and cancel only their own confirmed booking before the event begins.
- Cancelling restores the seats; repeated cancellation is rejected.
- Responsive SPA with discover, search/filter, booking history and admin screens.

## Repository layout

```text
backend/       FastAPI application and pytest suite
frontend/      React + Vite application and Vitest suite
prompts/       Complete AI conversation exports/copies for this assessment
screenshots/   Add genuine screenshots after running the application
render.yaml   Render deployment blueprint
vercel.json   Vercel SPA routing configuration
```

## Run locally

### Prerequisites

- Python 3.12+
- Node.js 20+
- Git

### 1. Backend

```bash
cd backend
python -m venv .venv
# Windows PowerShell:
.venv\Scripts\Activate.ps1
# macOS/Linux:
# source .venv/bin/activate
pip install -r requirements.txt
copy .env.example .env   # Windows; use cp on macOS/Linux
```

Edit `.env`. Set a unique, long `SECRET_KEY` and change the admin password. For local development, the default SQLite URL is sufficient.

```bash
uvicorn app.main:app --reload
```

API docs: http://localhost:8000/docs  
Health check: http://localhost:8000/health

The configured admin account is created at application startup if it does not exist. It is controlled by `ADMIN_EMAIL` and `ADMIN_PASSWORD`. Change the example credentials before exposing the service publicly.

### 2. Frontend

In another terminal:

```bash
cd frontend
npm install
copy .env.example .env   # Windows; use cp on macOS/Linux
npm run dev
```

Open http://localhost:5173. Set `VITE_API_URL` to the backend base URL if it is not `http://localhost:8000`.

### 3. Run tests

Backend:

```bash
cd backend
python -m pytest -q
```

Frontend:

```bash
cd frontend
npm install
npm test
npm run build
```

Do not claim tests passed until you have run them in your own environment. Save the actual terminal output in the submission as `TEST_REPORT.md` or add it to this README.

## API overview

All event and booking endpoints require `Authorization: Bearer <token>`. Admin operations additionally require an admin account.

| Method | Endpoint | Access | Purpose |
|---|---|---|---|
| POST | `/api/auth/register` | Public | Register |
| POST | `/api/auth/login` | Public | Login and receive JWT |
| GET | `/api/auth/me` | User | Current user |
| POST | `/api/events` | Admin | Create event |
| GET | `/api/events` | User | Upcoming events |
| GET | `/api/events/search` | User | Filter events |
| PUT | `/api/events/{id}` | Admin | Update event |
| DELETE | `/api/events/{id}` | Admin | Delete event without booking history |
| POST | `/api/events/{id}/book` | User | Book tickets: `{"tickets": 2}` |
| POST | `/api/events/{id}/add-seats` | Admin | Add seats: `{"seats": 50}` |
| GET | `/api/bookings/me` | User | Own bookings |
| POST | `/api/bookings/{id}/cancel` | Owner | Cancel own booking |

Search query parameters: `q`, `venue`, `category`, `date_from`, `date_to`, `min_price`, `max_price`.

## Data and business-rule notes

- Event codes and user emails have database uniqueness constraints.
- Prices are stored as fixed-precision numeric values; booking total is captured at booking time.
- Ticket quantity uses Pydantic integer validation with a minimum of one.
- Booking decrements inventory in a conditional database update to reduce overselling risk under concurrent requests. PostgreSQL is recommended for production concurrency.
- Cancellation checks ownership, status and event start time before restoring inventory.
- Events with booking history cannot be deleted, preserving booking audit history.
- API timestamps must include a timezone. Store and send ISO-8601 timestamps with an explicit offset (prefer UTC `Z`).

## Deployment

### Render (backend and PostgreSQL)

1. Push this repository to a new GitHub repository.
2. In Render, create a Blueprint from the repository; Render reads `render.yaml`.
3. Create/attach the PostgreSQL database and set `DATABASE_URL` from Render's internal database connection string if the blueprint does not populate it automatically.
4. Set `SECRET_KEY` to a cryptographically random value, `ADMIN_EMAIL` to your own admin email, and `ADMIN_PASSWORD` to a strong unique password.
5. Set `CORS_ORIGINS` to the exact deployed Vercel origin, e.g. `https://your-project.vercel.app`.
6. Deploy and verify `/health` and `/docs`.

### Vercel (frontend)

1. Import the same GitHub repository into Vercel.
2. Set **Root Directory** to `frontend`.
3. Set `VITE_API_URL` to the deployed Render API origin (no trailing slash).
4. Deploy. `vercel.json` configures SPA fallback when deploying from the repository root; if using `frontend` as root, add an equivalent rewrite in Vercel project settings if needed.
5. Update Render `CORS_ORIGINS` to the final Vercel URL and redeploy the backend.

Never commit `.env`, production credentials, database files or access tokens.

## TDD and Git workflow

The assessment asks for a visible Red-Green-Refactor history. Tests are included, but a ZIP cannot truthfully manufacture your local commit chronology. Create a fresh repository and make test-first commits as you work. Example sequence:

```bash
git init
git add backend/tests
git commit -m "test: define authentication and booking acceptance cases"
git add backend/app
git commit -m "feat: implement API and booking domain rules"
git add frontend
git commit -m "feat: build responsive React booking application"
git add README.md render.yaml vercel.json
 git commit -m "docs: document setup, tests and deployment"
```

For every commit where an AI tool contributed, add the required co-author trailer using the actual tool identity/email instructed by the assessment. Include two blank lines before `Co-authored-by`. Do not add a co-author trailer to commits that did not use AI.

## My AI Usage

**AI tools used:** ChatGPT (OpenAI).

**How it was used:** ChatGPT assisted with interpreting the assessment requirements, proposing the application architecture, scaffolding backend and frontend files, drafting automated tests, reviewing business-rule coverage, and preparing setup/deployment documentation. The developer must run the project, inspect generated code, resolve environment-specific issues, and verify every requirement before submission.

**Reflection:** AI accelerated repetitive scaffolding and helped turn the specification into a checklist of API contracts and edge cases. It is not a substitute for engineering judgment: generated code must be reviewed, tested, and understood. I remain responsible for the final design, correctness, security, and explanation of implementation decisions.

**Conversation history:** Add the complete, unedited export of every AI conversation used for this assessment to `prompts/` (or public share links in a text file). The assessment requires complete histories, not summaries. Redact secrets and personal information only. The included `prompts/README.md` explains what must be added; it is not a substitute for the actual exported history.

## Screenshots

Add genuine screenshots of the running application to `screenshots/` before submission. Suggested captures: login/register, event discovery/search, booking confirmation, My Bookings, and admin event management. Do not submit placeholder or fabricated screenshots.

## Before submitting

- [ ] Run all backend tests and frontend tests; fix failures.
- [ ] Run the production frontend build.
- [ ] Test all business rules manually against a real database.
- [ ] Test using separate normal-user and admin accounts.
- [ ] Verify deployed CORS, health endpoint, database persistence and environment variables.
- [ ] Add genuine screenshots and actual test report.
- [ ] Add complete unedited AI conversation exports in `prompts/`.
- [ ] Review every file and understand the code for the interview.
- [ ] Ensure first commit in the new repository is after receiving the assessment.
