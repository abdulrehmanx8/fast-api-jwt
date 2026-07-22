# FastAPI JWT Authentication System

A REST API built with FastAPI implementing user registration, login, and token-based authorization using JWT.

## Features

- User registration with hashed passwords (Argon2 via `pwdlib`)
- Login with JWT access token generation
- Protected routes using FastAPI dependency injection (`Depends`)
- Environment-based configuration (no hardcoded secrets)
- Proper error handling (invalid credentials, expired tokens, duplicate emails)

## Tech Stack

- **Framework:** FastAPI
- **Database:** PostgreSQL
- **ORM:** SQLAlchemy
- **Auth:** PyJWT, pwdlib (Argon2 password hashing)
- **Config:** python-dotenv

## Project Structure