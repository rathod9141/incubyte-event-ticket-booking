# Evently — Event Ticket Booking System

A full-stack event discovery and ticket booking application developed for the **Incubyte Software Craftsperson Apprenticeship — TDD Kata**.

Evently allows users to discover events, search and filter listings, book tickets, and manage their bookings. Administrators can create and manage events, update event details, and add seats. The application includes JWT authentication, role-based access control, inventory validation, booking cancellation, automated testing, and a responsive React frontend.

## Technology Stack

| Layer                    | Technology                    |
| ------------------------ | ----------------------------- |
| Backend                  | Python, FastAPI               |
| ORM                      | SQLAlchemy                    |
| Validation               | Pydantic                      |
| Database                 | SQLite                        |
| Authentication           | JWT, bcrypt                   |
| Frontend                 | React, Vite                   |
| Styling                  | Tailwind CSS                  |
| Backend Testing          | Pytest, FastAPI TestClient    |
| Frontend Testing         | Vitest, React Testing Library |
| Deployment Configuration | Render, Vercel                |

## Features

### Authentication and Authorization

- User registration and login.
- JWT-based authentication.
- Secure password hashing.
- Role-based access for normal users and administrators.
- Protected API endpoints.

### Event Management

- Admin-only event creation, updating, and deletion.
- Add additional seats to existing events.
- Display upcoming events.
- Event details include name, description, venue, category, date, ticket price, and seat availability.

### Event Discovery and Search

- Search events by name and text.
- Filter by venue and category.
- Filter by date range.
- Filter by minimum and maximum ticket price.

### Ticket Booking

- Book tickets for available events.
- Validate ticket quantity.
- Check event start time and available inventory.
- Prevent booking beyond available seats.
- Store booking details and booking-time total.

### Booking Management

- View personal booking history.
- Cancel confirmed bookings before the event starts.
- Restore seats when a booking is cancelled.
- Prevent repeated cancellation.
- Restrict users to managing their own bookings.

### Frontend

- Responsive React single-page application.
- Login and registration screens.
- Event discovery and search.
- Booking confirmation.
- Personal booking history.
- Admin event management.

## Repository Structure

```text
incubyte-event-ticket-booking/
│
├── backend/
│   ├── app/
│   │   └── main.py
│   ├── tests/
│   ├── requirements.txt
│   ├── .env.example
│   └── pytest.ini
│
├── frontend/
│   ├── src/
│   ├── public/
│   ├── package.json
│   └── .env.example
│
├── prompts/
│   ├── AI_Interaction_Summary.md
│   ├── Incubyte_AI_Usage_Disclosure_Final.pptx
│   ├── README.md
│   └── chat_history/
│
├── screenshots/
│   ├── 01-login.png
│   ├── 02-admin-dashboard.png
│   ├── 03-event-published.png
│   ├── 04-booking-confirmed.png
│   ├── 05-booking-cancelled.png
│   ├── 06-api-docs-1.png
│   ├── 07-api-docs-2.png
│   └── 08-tests-passed.png
│
├── render.yaml
├── vercel.json
├── .gitignore
└── README.md
```

## Prerequisites

- Python 3.13
- Node.js 20 or later
- npm
- Git

## Run Locally

### 1. Clone the Repository

```bash
git clone https://github.com/rathod9141/incubyte-event-ticket-booking.git

cd incubyte-event-ticket-booking
```

### 2. Backend Setup

Open PowerShell:

```powershell
cd backend

python -m venv venv

.\venv\Scripts\Activate.ps1

pip install -r requirements.txt

copy .env.example .env
```

Configure the `.env` file:

```env
DATABASE_URL=sqlite:///./event_booking.db
SECRET_KEY=replace-with-a-long-random-secret
ACCESS_TOKEN_EXPIRE_MINUTES=60
CORS_ORIGINS=http://localhost:5173
ADMIN_EMAIL=admin@example.com
ADMIN_PASSWORD=ChangeMe123!
```

Replace the example secret and administrator credentials with strong, unique values. Never commit your actual `.env` file.

Start the backend:

```powershell
uvicorn app.main:app --reload
```

Backend URL:

[http://localhost:8000](http://localhost:8000)

API documentation:

[http://localhost:8000/docs](http://localhost:8000/docs)

Health check:

[http://localhost:8000/health](http://localhost:8000/health)

The configured administrator account is created at application startup if it does not already exist.

### 3. Frontend Setup

Open another terminal:

```powershell
cd frontend

npm install

copy .env.example .env

npm run dev
```

Open the application:

[http://localhost:5173](http://localhost:5173)

If necessary, configure `VITE_API_URL` in the frontend environment file to point to the backend API.

## Running Tests

### Backend Tests

From the project root:

```powershell
cd backend

.\venv\Scripts\Activate.ps1

pytest -v
```

**Verified result:**

```text
10 passed, 1 warning
```

### Frontend Tests

From the project root:

```powershell
cd frontend

npm install

npm test
```

**Verified result:**

```text
Test Files  1 passed (1)
Tests       2 passed (2)
```

### Frontend Production Build

```powershell
npm run build
```

**Result:** Vite production build completed successfully.

## API Endpoints

### Authentication

| Method | Endpoint             | Description              |
| ------ | -------------------- | ------------------------ |
| POST   | `/api/auth/register` | Register a new user      |
| POST   | `/api/auth/login`    | Login and receive a JWT  |
| GET    | `/api/auth/me`       | Get current user details |

### Events

| Method | Endpoint                           | Access        | Description              |
| ------ | ---------------------------------- | ------------- | ------------------------ |
| GET    | `/api/events`                      | Authenticated | List upcoming events     |
| GET    | `/api/events/search`               | Authenticated | Search and filter events |
| POST   | `/api/events`                      | Admin         | Create an event          |
| PUT    | `/api/events/{event_id}`           | Admin         | Update an event          |
| DELETE | `/api/events/{event_id}`           | Admin         | Delete an event          |
| POST   | `/api/events/{event_id}/book`      | Authenticated | Book tickets             |
| POST   | `/api/events/{event_id}/add-seats` | Admin         | Add seats                |

### Bookings

| Method | Endpoint                            | Access        | Description            |
| ------ | ----------------------------------- | ------------- | ---------------------- |
| GET    | `/api/bookings/me`                  | Authenticated | View personal bookings |
| POST   | `/api/bookings/{booking_id}/cancel` | Booking owner | Cancel a booking       |

Protected endpoints require a bearer token:

```text
Authorization: Bearer <access_token>
```

## Business Rules and Validation

- Event codes and user email addresses must be unique.
- Ticket quantities must be positive integers.
- Users cannot book tickets for events that have already started.
- Booking requests cannot exceed available seat inventory.
- Seat inventory is updated when bookings are confirmed.
- Cancellation restores the booked seats.
- Users cannot cancel another user's booking.
- Repeated cancellation is rejected.
- Bookings cannot be cancelled after the event begins.
- Events with booking history cannot be deleted.
- Administrators cannot add seats to events that have already started.
- Booking totals are retained at the time of booking.

## Test-Driven Development

The project includes automated acceptance tests covering authentication, event management, booking operations, and business-rule validation.

A specific business rule was implemented using a test-first Red-Green workflow.

### Red — Write the failing test

An acceptance test was added to verify that administrators cannot add seats to an event that has already started.

Initially, the test failed because the API allowed the operation.

Commit:

```text
bfac514 test: reject adding seats after event starts
```

### Green — Implement the solution

The API was updated to check the event start time and return HTTP 400 when an administrator attempts to add seats after the event has started.

The new test passed.

Commit:

```text
5552202 fix: prevent adding seats after event starts
```

### Verification

The complete backend test suite was executed again, and all 10 tests passed.

This documents the Red-Green cycle for the additional business rule. It does not claim that every feature in the application was developed through a complete Red-Green-Refactor cycle.

## Screenshots

The `screenshots/` directory contains genuine application captures demonstrating:

1. Login screen.
2. Admin dashboard.
3. Published event.
4. Booking confirmation.
5. Booking cancellation.
6. API documentation.
7. API documentation endpoints.
8. Backend test results.

## Deployment Configuration

The repository includes configuration files for potential deployment using Render and Vercel.

### Backend — Render

1. Push the repository to GitHub.
2. Create a Render Blueprint using the repository.
3. Configure the backend service and PostgreSQL database.
4. Set the required environment variables:
   - `DATABASE_URL`
   - `SECRET_KEY`
   - `ADMIN_EMAIL`
   - `ADMIN_PASSWORD`
   - `CORS_ORIGINS`
5. Deploy the backend.
6. Verify the health endpoint and API documentation.

### Frontend — Vercel

1. Import the GitHub repository into Vercel.
2. Configure `frontend` as the root directory.
3. Set `VITE_API_URL` to the deployed backend API URL.
4. Deploy the frontend.
5. Configure backend CORS to allow the deployed frontend origin.

**Note:** Deployment configuration is included in the repository. Actual deployment should only be considered complete after verifying the deployed application, database persistence, and environment configuration.

## AI Usage Disclosure

**AI Tool Used:** ChatGPT by OpenAI.

ChatGPT was used as an assistance tool during development for:

- Understanding and breaking down assessment requirements.
- Planning the application architecture.
- Assisting with backend and frontend implementation.
- Drafting and reviewing automated tests.
- Identifying edge cases and validating business rules.
- Debugging implementation and environment issues.
- Preparing documentation and submission materials.

Generated code and suggestions were reviewed and tested during development.

### Reflection

AI assistance helped accelerate development and provided guidance during implementation and debugging. However, generated code requires careful review, testing, and understanding.

I take responsibility for the final implementation, application behavior, security considerations, and the ability to explain the technical decisions made during development.

### Conversation History

The `prompts/` directory contains AI usage documentation and interaction summaries.

Where the assessment requires complete, unedited AI conversation histories, the actual conversation exports or share links must be included. Summaries are not a replacement for complete conversation records.

## Final Submission Checklist

- [x] Backend application implemented.
- [x] Frontend application implemented.
- [x] JWT authentication and role-based authorization.
- [x] Event creation and management.
- [x] Ticket booking and cancellation.
- [x] Seat inventory validation.
- [x] Additional test for preventing seat additions after an event starts.
- [x] Backend tests: 10 passed.
- [x] Frontend tests: 2 passed.
- [x] Frontend production build successful.
- [x] Application screenshots included.
- [x] AI usage documentation included.
- [x] Add complete, unedited AI conversation exports if required.
- [x] Verify the final GitHub repository and submission requirements.

## GitHub Repository

[https://github.com/rathod9141/incubyte-event-ticket-booking](https://github.com/rathod9141/incubyte-event-ticket-booking)

---

**Project:** Evently — Event Ticket Booking System
**Assessment:** Incubyte Software Craftsperson Apprenticeship
**Developer:** Vishal Rathod
