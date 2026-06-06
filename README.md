# FastAPI OTP JWT Authentication

A simple authentication system built with FastAPI, SQLAlchemy, SQLite, OTP verification, and JWT tokens.

## Features

- OTP Generation
- OTP Verification
- JWT Token Creation
- JWT Token Validation
- SQLite Database
- SQLAlchemy ORM

## Technologies Used

- FastAPI
- SQLAlchemy
- SQLite
- Python-JOSE
- Pydantic

## Installation

Clone the repository:

```bash
git clone https://github.com/YOUR_USERNAME/fastapi-otp-jwt-auth.git
```

Move into the project folder:

```bash
cd fastapi-otp-jwt-auth
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the application:

```bash
uvicorn main:app --reload
```

## API Endpoints

### Verify OTP

POST

```text
/verify
```

Request Body:

```json
{
    "otp": 1234
}
```

### Validate JWT Token

GET

```text
/token?token=YOUR_TOKEN
```

## Author

Gautam Parmar