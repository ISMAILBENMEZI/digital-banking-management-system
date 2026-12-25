# 🏦 Digital Banking Management System (DBMS)

A secure and modular REST API for managing banking operations, customers, managers, bank accounts, and financial transactions.

Built with **Python, FastAPI, PostgreSQL, SQLAlchemy, and Docker**, this project provides a structured backend solution for digital banking management, with JWT authentication, role-based access control, automated testing, and an AI-powered banking assistant.

**Repository:** [ISMAILBENMEZI/digital-banking-management-system](https://github.com/ISMAILBENMEZI/digital-banking-management-system)

---

## 📌 Table of Contents

- [Project Overview](#-project-overview)
- [Key Features](#-key-features)
- [User Roles](#-user-roles)
- [Business Rules](#-business-rules)
- [Architecture](#-architecture)
- [Project Structure](#-project-structure)
- [Technology Stack](#-technology-stack)
- [Database Design](#-database-design)
- [Authentication and Security](#-authentication-and-security)
- [AI Banking Assistant](#-ai-banking-assistant)
- [Automated Testing](#-automated-testing)
- [Getting Started](#-getting-started)
- [Environment Configuration](#-environment-configuration)
- [Running with Docker](#-running-with-docker)
- [API Documentation](#-api-documentation)
- [Useful Commands](#-useful-commands)
- [Financial Operation Examples](#-financial-operation-examples)

---

## 📖 Project Overview

FinBank Solutions previously managed banking accounts and transactions using Excel files and paper-based records. This approach created several challenges, including data-entry errors, balance inconsistencies, and limited transaction traceability.

The Digital Banking Management System was developed to provide a centralized backend application that manages customers, managers, accounts, and financial operations through a RESTful API.

The application follows a **Modular Monolith Architecture**, with each business domain organized into independent modules while sharing the same application and database infrastructure.

The system focuses on:

- Secure authentication and authorization.
- Reliable financial operations.
- Consistent account balances.
- Transaction history and traceability.
- Clear separation of business responsibilities.
- Automated testing and containerized deployment.

---

## ✨ Key Features

### 1. User Management

- Create and manage users.
- Support three user roles: Client, Manager, and Administrator.
- Unique email validation.
- Manage user account status.
- Block and unblock users.
- Retrieve user information.

### 2. Manager and Client Assignment

- Assign clients to managers.
- Manage client-manager assignments.
- Retrieve clients assigned to a manager.
- Support client searching.

### 3. Bank Account Management

- Create Current and Savings accounts.
- Automatically generate unique account numbers.
- Initialize accounts with a zero balance.
- Retrieve account details and balances.
- Block and unblock accounts.
- Prevent duplicate account types for the same client.

### 4. Financial Operations

The system supports three main financial operations:

**Deposits**

- Add money to a bank account.
- Record the financial transaction.
- Update the account balance.

**Withdrawals**

- Withdraw money from an account.
- Validate withdrawal limits.
- Prevent negative account balances.
- Record the transaction.

**Transfers**

- Transfer money between eligible accounts.
- Validate source and destination accounts.
- Update both account balances.
- Record the transfer in transaction history.

Financial operations use database transactions to guarantee atomicity and prevent partial updates when an operation fails.

### 5. Transaction Management

- Store financial transaction records.
- Support deposits, withdrawals, and transfers.
- Retrieve transaction history.
- Associate transactions with their corresponding accounts.
- Preserve transaction records.

### 6. Search and Data Retrieval

The application provides search and data retrieval capabilities for relevant resources, with filtering and pagination support in implemented list endpoints.

### 7. AI-Powered Banking Assistant

- Integrate an external Google Gemini API.
- Answer general banking questions.
- Explain deposits, withdrawals, transfers, and account types.
- Respond in the same language as the user.
- Use a dedicated banking system prompt.
- Handle external API errors.

---

## 👥 User Roles

The application implements Role-Based Access Control (RBAC) with three roles.

| Role         | Responsibilities                                                                                     |
| ------------ | ---------------------------------------------------------------------------------------------------- |
| CLIENT       | View personal accounts, perform financial operations, and consult transaction history.               |
| GESTIONNAIRE | Manage assigned clients, create and manage their accounts, and access authorized client information. |
| ADMIN        | Manage users and assignments and access administrative resources.                                    |

Each protected endpoint checks the authenticated user's permissions before allowing access to the requested operation.

---

## 📏 Business Rules

The system implements banking rules to maintain financial consistency and prevent invalid operations.

### Account Rules

- Only clients can own bank accounts.
- Each client can have at most one Current account and one Savings account.
- Every account has a unique automatically generated account number.
- Initial account balance is zero.
- Account owner and account type cannot be modified.
- Blocked accounts cannot send or receive financial operations.

### Withdrawal Limits

Withdrawal limits depend on the account type.

| Account Type | Maximum per Operation | Maximum per Day |
| ------------ | --------------------: | --------------: |
| Current      |             2,000 MAD |       5,000 MAD |
| Savings      |               500 MAD |       1,000 MAD |

Only withdrawals count toward the daily withdrawal limit.

### Transaction Rules

- Transaction amounts must be strictly positive.
- An account balance cannot become negative.
- Account balances change only through financial operations.
- Transfers require two distinct active accounts belonging to the same client.
- Transfers must update both accounts consistently.
- Financial operations must be atomic.
- Transaction records cannot be modified or deleted through the application.

---

## 🏗️ Architecture

The project follows a **Modular Monolith Architecture** with a layered structure.

Each business domain is organized into its own module, making the application easier to maintain, test, and extend.

### Layered Architecture

The main request flow follows:

```text
Client Request
      |
      v
    Router
      |
      v
    Service
      |
      v
  Repository
      |
      v
   Database
```

**Router Layer**

- Defines REST API endpoints.
- Validates incoming requests through Pydantic schemas.
- Handles dependency injection using FastAPI `Depends()`.
- Returns structured HTTP responses.

**Service Layer**

- Contains business logic.
- Implements business rules and validations.
- Coordinates operations between different modules through their service contracts.
- Defines abstract service contracts using Python `ABC`.

**Repository Layer**

- Handles database operations.
- Performs queries and persistence operations.
- Separates database access from business logic.

**Database Layer**

- Uses SQLAlchemy ORM.
- Manages database sessions.
- Stores application data in PostgreSQL.

### Core Module

The `core` module contains shared application infrastructure:

- Application configuration.
- Database connection and session management.
- Centralized exception handling.
- Shared security utilities.
- Common application components.

### Dependency Injection

FastAPI dependency injection is used to manage:

- Database sessions.
- Repositories.
- Services.
- Authentication dependencies.
- Authorization checks.

Repositories and services are created per request through the dependency system.

### Service Contracts

Business modules communicate through service interfaces rather than directly accessing each other's repositories.

This approach reduces coupling and keeps responsibilities separated.

---

## 📂 Project Structure

The project follows a feature-based modular structure.

```text
digital-banking-management-system/
│
├── app/
│   ├── main.py
│   │
│   ├── core/
│   │   ├── config.py
│   │   ├── database.py
│   │   ├── security.py
│   │   ├── authorization.py
│   │   ├── exceptions.py
│   │   └── exception_handlers.py
│   │
│   └── modules/
│       ├── users/
│       ├── assignments/
│       ├── accounts/
│       ├── transactions/
│       ├── auth/
│       └── assistant/
│
├── alembic/
│   └── versions/
│
├── tests/
│   ├── unit/
│   │   ├── test_account_service.py
│   │   └── test_assignment_service.py
│   │
│   ├── integration/
│   │   └── test_auth_api.py
│   │
│   └── conftest.py
│
├── .env.example
├── .dockerignore
├── .gitignore
├── alembic.ini
├── Dockerfile
├── docker-compose.yml
├── pyproject.toml
├── uv.lock
└── README.md
```

Each business module follows a consistent internal structure:

```text
module_name/
│
├── models.py
├── schemas.py
├── mapper.py
├── repository.py
├── service.py
├── service_impl.py
├── exceptions.py
├── dependencies.py
└── router.py
```

| File              | Responsibility                                          |
| ----------------- | ------------------------------------------------------- |
| `models.py`       | SQLAlchemy database models.                             |
| `schemas.py`      | Pydantic request and response schemas.                  |
| `mapper.py`       | Mapping between SQLAlchemy models and Pydantic schemas. |
| `repository.py`   | Database queries and persistence.                       |
| `service.py`      | Abstract service contract.                              |
| `service_impl.py` | Business logic implementation.                          |
| `exceptions.py`   | Module-specific exceptions.                             |
| `dependencies.py` | Dependency injection configuration.                     |
| `router.py`       | REST API endpoints.                                     |

---

## 🛠️ Technology Stack

### Backend

| Technology        | Purpose                                        |
| ----------------- | ---------------------------------------------- |
| Python 3.12       | Main programming language.                     |
| FastAPI           | REST API framework.                            |
| Pydantic 2        | Request validation and response serialization. |
| Pydantic Settings | Environment-based configuration.               |
| SQLAlchemy 2      | ORM and database interactions.                 |
| PostgreSQL        | Relational database.                           |
| Alembic           | Database schema migrations.                    |
| Uvicorn           | ASGI application server.                       |

### Authentication and Security

| Technology | Purpose                                   |
| ---------- | ----------------------------------------- |
| PyJWT      | JWT token generation and validation.      |
| bcrypt     | Secure password hashing and verification. |
| HTTPBearer | Bearer token authentication.              |
| RBAC       | Role-based authorization.                 |

### AI Integration

| Technology        | Purpose                            |
| ----------------- | ---------------------------------- |
| Google Gemini API | External LLM provider.             |
| google-genai      | Official Google Gen AI Python SDK. |

### Testing

| Technology    | Purpose                                   |
| ------------- | ----------------------------------------- |
| Pytest        | Automated testing framework.              |
| pytest-cov    | Code coverage measurement.                |
| HTTPX         | HTTP client used with FastAPI TestClient. |
| unittest.mock | Mocking dependencies in unit tests.       |

### Development and DevOps

| Technology     | Purpose                                       |
| -------------- | --------------------------------------------- |
| uv             | Python dependency and environment management. |
| Docker         | Application containerization.                 |
| Docker Compose | Multi-container application management.       |
| Git and GitHub | Version control and source code management.   |

---

## 🗄️ Database Design

The application uses PostgreSQL as its relational database and SQLAlchemy 2 as its ORM.

The main database entities are:

| Entity      | Description                                                     |
| ----------- | --------------------------------------------------------------- |
| Role        | Defines application roles.                                      |
| User        | Stores client, manager, and administrator information.          |
| Assignment  | Associates clients with managers.                               |
| Account     | Stores bank account information and balances.                   |
| Transaction | Stores financial transaction records.                           |
| Deposit     | Associates deposits with their accounts.                        |
| Withdrawal  | Associates withdrawals with their accounts.                     |
| Transfer    | Stores source and destination account references for transfers. |

### Database Relationships

- Each user has one role.
- A manager can be assigned multiple clients.
- Each client has one manager.
- A client can own multiple accounts, subject to account-type restrictions.
- An account can have multiple financial transactions.
- Deposits and withdrawals are associated with accounts.
- Transfers reference both source and destination accounts.

### Database Migrations

Alembic manages database schema changes.

Create a migration:

```bash
uv run alembic revision --autogenerate -m "migration description"
```

Apply migrations:

```bash
uv run alembic upgrade head
```

Rollback the latest migration:

```bash
uv run alembic downgrade -1
```

Check the current migration:

```bash
uv run alembic current
```

---

## 🔐 Authentication and Security

The application uses stateless JWT authentication.

### JWT Authentication

Two token types are implemented:

**Access Token**

- Used to access protected endpoints.
- Has a configurable expiration time.
- Must be provided in the Authorization header.

**Refresh Token**

- Used to obtain a new access token.
- Has a longer configurable expiration time.
- Must be presented through the refresh endpoint.

### Authentication Flow

```text
          Login Request
                |
                v
       Validate Credentials
                |
                v
        Generate JWT Tokens
                |
                v
       Access Protected Routes
                |
                v
       Validate Access Token
                |
                v
       Check User Status and Role
                |
                v
         Execute Operation
```

### Security Features

- Password hashing using bcrypt.
- JWT signature validation.
- Token type validation.
- Token expiration validation.
- Role-Based Access Control (RBAC).
- Blocked-user access prevention.
- Resource ownership validation.
- IDOR protection through resource authorization checks.
- Centralized handling of authentication and authorization errors.

### Authentication Endpoints

| Method | Endpoint        | Description                                      |
| ------ | --------------- | ------------------------------------------------ |
| POST   | `/auth/login`   | Authenticate a user and obtain JWT tokens.       |
| POST   | `/auth/refresh` | Obtain a new access token using a refresh token. |

For protected endpoints, provide the access token:

```http
Authorization: Bearer YOUR_ACCESS_TOKEN
```

---

## 🤖 AI Banking Assistant

The project integrates an external Large Language Model through the Google Gemini API.

The assistant is designed to help users understand common banking operations and services.

### Capabilities

- Explain banking concepts.
- Answer questions about Current and Savings accounts.
- Explain deposits, withdrawals, and transfers.
- Provide general banking information.
- Respond in the same language as the user's question.

### System Prompt

A dedicated system prompt defines the assistant's responsibilities and behavior.

It instructs the assistant to:

- Provide clear and professional answers.
- Avoid inventing account information or banking policies.
- Never claim to perform financial operations.
- Never request passwords, PIN codes, or full card numbers.
- Direct users to the appropriate banking endpoints for personal account information.

### Generation Configuration

The integration supports configurable generation settings:

- Temperature.
- Top-p.
- Maximum output tokens.

The selected Gemini model is configured through environment variables.

### Assistant Endpoint

| Method | Endpoint          | Description                                                   |
| ------ | ----------------- | ------------------------------------------------------------- |
| POST   | `/assistant/chat` | Send a banking question and receive an AI-generated response. |

Example request:

```json
{
  "message": "What is the difference between a current account and a savings account?"
}
```

Example response:

```json
{
  "answer": "A current account is generally used for everyday banking operations, while a savings account is designed to help customers save money."
}
```

The assistant endpoint is protected by JWT authentication.

**Important:** The assistant provides general banking information and does not directly access customer balances or execute financial operations.

---

## 🧪 Automated Testing

The project uses Pytest for unit and integration testing.

### Unit Tests

Unit tests focus on business logic independently of the database.

They use `unittest.mock` to isolate service dependencies.

The implemented unit tests cover:

- Successful account creation.
- Account creation failure when the account type already exists.
- Successful client-manager assignment.
- Assignment failure when the client is invalid.

### Integration Tests

Integration tests validate API behavior through FastAPI `TestClient`.

They use an in-memory SQLite database to avoid depending on the development PostgreSQL database.

The authentication API tests cover:

- Successful login.
- Invalid login credentials.
- Accessing a protected endpoint without a token.
- Accessing a protected endpoint with a valid access token.

### Running Tests

Run all tests:

```bash
uv run pytest
```

Run unit tests only:

```bash
uv run pytest tests/unit
```

Run integration tests only:

```bash
uv run pytest tests/integration
```

Run tests with code coverage:

```bash
uv run pytest --cov=app --cov-report=term-missing
```

Generate an HTML coverage report:

```bash
uv run pytest --cov=app --cov-report=term-missing --cov-report=html
```

Open the generated report:

```text
htmlcov/index.html
```

The coverage report helps identify untested code paths and areas that need additional tests.

---

## 🚀 Getting Started

You can run the application locally or with Docker Compose.

### Prerequisites

For local development:

- Python 3.12+
- PostgreSQL
- uv
- Git

For containerized execution:

- Docker Desktop or Docker Engine
- Docker Compose

### 1. Clone the Repository

```bash
git clone https://github.com/ISMAILBENMEZI/digital-banking-management-system.git
```

Navigate to the project directory:

```bash
cd digital-banking-management-system
```

### 2. Install Dependencies

Install the project dependencies using uv:

```bash
uv sync
```

This command creates the virtual environment and installs the dependencies defined in `pyproject.toml` and `uv.lock`.

### 3. Configure Environment Variables

Create a `.env` file in the project root:

```bash
cp .env.example .env
```

On Windows PowerShell, you can also copy it using:

```powershell
Copy-Item .env.example .env
```

Update the environment variables with your local configuration.

### 4. Configure PostgreSQL

Create a PostgreSQL database for the application.

For example:

```sql
CREATE DATABASE digital_banking;
```

Configure the database connection string in `.env`.

### 5. Run Database Migrations

```bash
uv run alembic upgrade head
```

### 6. Start the Application

Run the development server:

```bash
uv run uvicorn app.main:app --reload
```

The API will be available at:

```text
http://localhost:8000
```

---

## ⚙️ Environment Configuration

The application uses Pydantic Settings to load configuration values from environment variables and the `.env` file.

Create your `.env` file using `.env.example` as a template.

Example configuration:

```env
APP_NAME="Digital Banking Management System"
DEBUG=False

# Database
DATABASE_URL=postgresql+psycopg://username:password@localhost:5432/digital_banking

# JWT Authentication
JWT_SECRET_KEY=your_secure_random_secret_key
JWT_ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=15
REFRESH_TOKEN_EXPIRE_DAYS=7

# Google Gemini API
GEMINI_API_KEY=your_gemini_api_key
GEMINI_MODEL=your_configured_gemini_model
GEMINI_TEMPERATURE=0.3
GEMINI_TOP_P=0.8
GEMINI_MAX_TOKENS=1024
```

Use the PostgreSQL connection URL format supported by your installed database driver.

### Environment Variables

| Variable                      | Description                          |
| ----------------------------- | ------------------------------------ |
| `APP_NAME`                    | Application name.                    |
| `DEBUG`                       | Enables or disables debug mode.      |
| `DATABASE_URL`                | PostgreSQL database connection URL.  |
| `JWT_SECRET_KEY`              | Secret key used to sign JWT tokens.  |
| `JWT_ALGORITHM`               | JWT signing algorithm.               |
| `ACCESS_TOKEN_EXPIRE_MINUTES` | Access token lifetime in minutes.    |
| `REFRESH_TOKEN_EXPIRE_DAYS`   | Refresh token lifetime in days.      |
| `GEMINI_API_KEY`              | Google Gemini API key.               |
| `GEMINI_MODEL`                | Gemini model identifier.             |
| `GEMINI_TEMPERATURE`          | Text generation temperature setting. |
| `GEMINI_TOP_P`                | Top-p generation setting.            |
| `GEMINI_MAX_TOKENS`           | Maximum generated output tokens.     |

**Security Notes**

- Never commit `.env` to GitHub.
- Never expose your JWT secret key.
- Never publish your Gemini API key.
- Use `.env.example` to document required configuration variables without exposing real credentials.

---

## 🐳 Running with Docker

The project includes Docker configuration to run FastAPI and PostgreSQL in separate containers.

### Docker Architecture

```text
             Docker Compose
                    |
          ---------------------
          |                   |
          v                   v
    FastAPI Container   PostgreSQL Container
          |                   |
          |                   |
          +---- Docker -------+
                Network
                    |
                    v
             Persistent Volume
```

### Docker Components

**Dockerfile**

Defines the FastAPI image:

- Python 3.12 base image.
- uv installation.
- Dependency installation.
- Application source code.
- Database migration execution.
- Uvicorn startup.

**Docker Compose**

Manages the application services:

- FastAPI service.
- PostgreSQL service.
- Internal Docker network.
- Persistent PostgreSQL volume.
- Environment variable configuration.
- PostgreSQL healthcheck.
- API healthcheck.

### Build and Start Containers

```bash
docker compose up --build -d
```

### Check Container Status

```bash
docker compose ps
```

### View Application Logs

```bash
docker compose logs -f
```

View only API logs:

```bash
docker compose logs -f api
```

View PostgreSQL logs:

```bash
docker compose logs -f db
```

### Stop Containers

```bash
docker compose down
```

### Restart the API

```bash
docker compose restart api
```

### Rebuild the Application

```bash
docker compose up --build -d
```

### Stop Containers and Remove Database Volume

```bash
docker compose down -v
```

**Warning:** This command deletes the PostgreSQL persistent volume and its stored database data. Use it only when you intentionally want to remove that data.

### Access the Application

Once the containers are running:

- API: `http://localhost:8000`
- Swagger: `http://localhost:8000/docs`
- ReDoc: `http://localhost:8000/redoc`

---

## 📚 API Documentation

FastAPI automatically generates interactive API documentation through OpenAPI.

After starting the application, access:

| Documentation | URL                                |
| ------------- | ---------------------------------- |
| Swagger UI    | http://localhost:8000/docs         |
| ReDoc         | http://localhost:8000/redoc        |
| OpenAPI JSON  | http://localhost:8000/openapi.json |

Swagger UI allows you to:

- Explore available endpoints.
- Inspect request and response schemas.
- Execute API requests.
- Test authentication using JWT Bearer tokens.
- Review HTTP response codes.

---

## 💻 Useful Commands

### Dependency Management

Install dependencies:

```bash
uv sync
```

Add a production dependency:

```bash
uv add package_name
```

Add a development dependency:

```bash
uv add --dev package_name
```

Remove a dependency:

```bash
uv remove package_name
```

Run a Python command:

```bash
uv run python -m module_name
```

### Development Server

```bash
uv run uvicorn app.main:app --reload
```

### Database Migrations

```bash
uv run alembic upgrade head
uv run alembic downgrade -1
uv run alembic current
uv run alembic revision --autogenerate -m "migration description"
```

### Testing

```bash
uv run pytest
uv run pytest tests/unit
uv run pytest tests/integration
uv run pytest --cov=app --cov-report=term-missing --cov-report=html
```

### Docker

```bash
docker compose config
docker compose up --build -d
docker compose ps
docker compose logs -f
docker compose down
```

---

## 🔄 Financial Operation Examples

The following examples illustrate the expected API request structure. Actual endpoint paths and required fields should be checked in Swagger.

### Login

```http
POST /auth/login
Content-Type: application/json
```

### Ask the Banking Assistant

```http
POST /assistant/chat
Authorization: Bearer YOUR_ACCESS_TOKEN
Content-Type: application/json
```

```json
{
  "message": "How can I transfer money between my accounts?"
}
```

### Protected API Requests

For protected banking operations, include:

```http
Authorization: Bearer YOUR_ACCESS_TOKEN
```

Use Swagger UI to inspect the exact request schemas for account creation, deposits, withdrawals, transfers, and transaction history.

---

## 🎯 Project Objectives

This project demonstrates practical implementation of:

- Modular Monolith Architecture.
- Object-Oriented Programming.
- Abstract service contracts using ABC.
- Dependency Injection.
- REST API development.
- Relational database design.
- SQLAlchemy ORM.
- Database migrations.
- JWT authentication.
- Role-Based Access Control.
- Resource-level authorization and IDOR prevention.
- Atomic financial transactions.
- Centralized exception handling.
- Automated unit and integration testing.
- Code coverage analysis.
- External LLM API integration.
- Docker containerization and multi-container orchestration.

---

## 👨‍💻 Author

**Ismail Ben Mezi**

- GitHub: [ISMAILBENMEZI](https://github.com/ISMAILBENMEZI)
- Repository: [Digital Banking Management System](https://github.com/ISMAILBENMEZI/digital-banking-management-system)

