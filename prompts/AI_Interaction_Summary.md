1. 01_Requirement_Analysis.md
AI Interaction Record – Requirement Analysis
Project: Event Ticket Booking System
Assessment: Incubyte – Software Craftsperson
AI Tool: ChatGPT
Objective
Understand the assessment requirements and establish a suitable technical approach before implementation.
Interaction 1: Requirement Understanding
Prompt:
Act as a senior software engineer and analyse the requirements for an Event Ticket Booking System. Identify the essential features, user roles, application workflows and technical requirements.

AI Assistance:
The requirements were organized into the following functional areas:
- User registration and authentication.
- JWT-based authorization.
- Admin and regular user roles.
- Event creation, updating and deletion.
- Event discovery and search.
- Seat availability management.
- Ticket booking and cancellation.
- Persistent database storage.
Interaction 2: Architecture Planning
Prompt:
Recommend a suitable full-stack architecture using FastAPI, React and a persistent database. Explain how the frontend, backend and database should communicate.

AI Assistance:
A frontend-backend architecture was discussed, with React handling the user interface, FastAPI exposing REST endpoints and SQLAlchemy managing database operations.
Outcome
The project scope and major application components were identified before development.




2. 02_Backend_Development.md
AI Interaction Record – Backend Development
Project: Event Ticket Booking System
Technology: Python, FastAPI, SQLAlchemy
Objective
Develop a structured REST API supporting authentication, event management and ticket booking.
Interaction 1: Backend Structure
Prompt:
Help organize a FastAPI backend using separate modules for application configuration, database connections, models, schemas, authentication and API routes.

AI Assistance:
A modular backend structure was discussed to separate database operations, application logic and request validation.
Interaction 2: Authentication
Prompt:
Explain how to implement user registration, login and JWT-based authentication in FastAPI. Include role-based access for administrators and regular users.

AI Assistance:
Authentication and authorization requirements were addressed, including password hashing, token generation and protected endpoints.
Interaction 3: Event Management
Prompt:
Implement REST API functionality for creating, retrieving, updating and deleting events. Restrict event management operations to administrators.

AI Assistance:
The event management endpoints and their validation requirements were developed.
Outcome
The backend provides authentication, protected event management, event search and booking-related API operations.




3. 03_Frontend_Development.md
AI Interaction Record – Frontend Development
Project: Event Ticket Booking System
Technology: React, Vite, Tailwind CSS
Objective
Build a responsive single-page application that communicates with the FastAPI backend.
Interaction 1: Component Structure
Prompt:
Suggest a React component structure for an event booking application with authentication, event listings, booking functionality and an administrator dashboard.

AI Assistance:
The frontend was organized into reusable components for authentication, event cards, administration and API communication.
Interaction 2: API Integration
Prompt:
Explain how to connect a React frontend to FastAPI endpoints and handle authentication tokens, API responses and errors.

AI Assistance:
The API integration approach was discussed, including request handling and authenticated operations.
Interaction 3: User Interface
Prompt:
Help create a clean and responsive event discovery interface with event information, search options and booking actions.

AI Assistance:
UI structure, component responsibilities and styling improvements were discussed.
Outcome
The frontend supports user authentication, event discovery, administrative event management and ticket booking workflows.




4. 04_Testing_and_Debugging.md
AI Interaction Record – Testing and Debugging
Project: Event Ticket Booking System
Testing: Pytest and manual application verification
Objective
Validate application behaviour and identify potential issues in the booking workflow.
Interaction 1: Test Planning
Prompt:
Identify important test scenarios for authentication, event management, seat availability, booking and cancellation in an event ticket booking application.

AI Assistance:
Test scenarios were discussed for successful operations, invalid requests, authorization failures and booking restrictions.
Interaction 2: Backend Testing
Prompt:
Help structure Pytest tests for the FastAPI application, including authentication, event operations and booking validation.

AI Assistance:
Test organization and expected outcomes were reviewed.
Interaction 3: Debugging
Prompt:
Help investigate backend and frontend development errors. Explain how to identify configuration problems and validate that the application starts correctly.

AI Assistance:
Troubleshooting guidance was provided for development environment and application configuration issues.
Verification Results
- Backend automated tests: 9 passed.
- User registration and login: manually exercised.
- Admin event creation: manually exercised.
- Event listing: manually exercised.
- Booking and cancellation: manually exercised.
- API documentation: opened and reviewed.
Outcome
The backend test suite passed, and the principal application workflows were exercised locally.




5. 05_Documentation_and_Submission.md
AI Interaction Record – Documentation and Submission
Project: Event Ticket Booking System
Assessment: Incubyte – Software Craftsperson
Objective
Prepare the project for evaluation with organized documentation, testing evidence and a public GitHub repository.
Interaction 1: Project Documentation
Prompt:
Help prepare a professional README for the Event Ticket Booking System. Include project overview, technology stack, architecture, installation instructions, environment configuration and API endpoints.

AI Assistance:
The README structure and documentation sections were reviewed.
Interaction 2: Testing Documentation
Prompt:
Organize the testing results and explain how to document backend test execution and manual verification.

AI Assistance:
A test report structure was prepared to record automated and manual verification.
Interaction 3: AI Usage Disclosure
Prompt:
Help prepare a professional AI Usage Disclosure explaining the areas where AI tools supported development and how the candidate reviewed and verified the work.

AI Assistance:
An AI Usage Disclosure presentation was prepared to explain AI involvement and candidate responsibility.
Interaction 4: GitHub Submission
Prompt:
Explain how to initialize Git, create a public GitHub repository, commit project files and push the application source code.

AI Assistance:
Git setup, repository creation, branch configuration and upload steps were discussed.
Outcome
The project was organized and uploaded to a public GitHub repository with source code, screenshots, testing documentation and AI usage disclosure.