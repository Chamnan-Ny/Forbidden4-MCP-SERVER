# Go-backend for super revenge

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-ECCD337DE66B41BF`
> Repository: TCP1P/TECHCOMPFEST-CTF-2026-Quals
> Original path: Web/super revenge/src/mission-control-system/readMe.md
> Source: https://github.com/TCP1P/TECHCOMPFEST-CTF-2026-Quals/blob/4dec18a5eed508ac09170bd85b36455c32d3de6f/Web/super%20revenge/src/mission-control-system/readMe.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `jwt`
**Platform:** TECHCOMPFEST CTF 2026 Quals
**Difficulty:** 

## Description

RESTful API Design: Clean and consistent API endpoints following REST principles PostgreSQL Database: Robust data persistence with GORM ORM JWT Authentication: Secure user authentication and authorization Structured Logging: Comprehensive logging with Zap logger API Documentation: Auto-generated Swagger documentation Environment Configuration: Flexible configuration via environment variables Graceful Shutdown: Proper handling of server shutdown Middleware Support: Extensible middleware architecture DTO Pattern: Clean separation of data transfer objects Repository Pattern: Separation of data access logic Service Layer: Business logic encapsulation

## Concept

RESTful API Design: Clean and consistent API endpoints following REST principles PostgreSQL Database: Robust data persistence with GORM ORM JWT Authentication: Secure user authentication and authorization Structured Logging: Comprehensive logging with Zap logger API Documentation: Auto-generated Swagger documentation Environment Configuration: Flexible configuration via environment variables Graceful Shutdown: Proper handling of server shutdown Middleware Support: Extensible middleware architecture DTO Pattern: Clean separation of data transfer objects Repository Pattern: Separation of data access logic Service Layer: Business logic encapsulation

## Objective

Reproduce the documented solution for Go-backend for super revenge and recover the flag.

## Prerequisites

- Go 1.18 or higher PostgreSQL 12 or higher Git

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Installation
- Installation (command 2)
- Installation (command 3)
- Regenerating Swagger Documentation

## Tools

file, john, git

## Phases

### analysis: Installation

1. Clone the repository: 1. Install dependencies: 1. Set up environment variables by creating a .env file in the project root: 1. Run the application: Or use the development script for hot reloading:

```bash
git clone https://github.com/yourusername/todoAPIGo.git
cd todoAPIGo
```

### analysis: Installation (command 2)

1. Clone the repository: 1. Install dependencies: 1. Set up environment variables by creating a .env file in the project root: 1. Run the application: Or use the development script for hot reloading:

```bash
go mod download
```

### analysis: Installation (command 3)

1. Clone the repository: 1. Install dependencies: 1. Set up environment variables by creating a .env file in the project root: 1. Run the application: Or use the development script for hot reloading:

Documented artifact:
DB_HOST=localhost
DB_PORT=5432
DB_USER=postgres
DB_PASSWORD=your_password
DB_NAME=todo_api
DB_SSL_MODE=disable
PORT=8080
ENV=development
JWT_SECRET=your-256-bit-secret

### analysis: Regenerating Swagger Documentation

After making changes to the API, regenerate the Swagger documentation:

```bash
swag init
```

### analysis: Registration

Request body:

Documented artifact:
POST /api/v1/auth/register

### analysis: Registration (command 2)

Request body:

Documented artifact:
{
  "email": "user@example.com",
  "password": "securepassword",
  "name": "John Doe"
}

### analysis: Login

Request body: Response:

Documented artifact:
POST /api/v1/auth/login

### analysis: Login (command 2)

Request body: Response:

Documented artifact:
{
  "email": "user@example.com",
  "password": "securepassword"
}

### analysis: Login (command 3)

Request body: Response:

Documented artifact:
{
  "success": true,
  "status": 200,
  "message": "Login successful",
  "payload": {
    "id": 1,
    "email": "user@example.com",
    "name": "John Doe",
    "token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9..."
  }
}

### analysis: Using the Token

For protected endpoints, include the token in the Authorization header:

Documented artifact:
Authorization: Bearer eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...

## Source

- Repository: `TCP1P/TECHCOMPFEST-CTF-2026-Quals`
- Path: `Web/super revenge/src/mission-control-system/readMe.md`
- Commit: `4dec18a5eed508ac09170bd85b36455c32d3de6f`
- URL: https://github.com/TCP1P/TECHCOMPFEST-CTF-2026-Quals/blob/4dec18a5eed508ac09170bd85b36455c32d3de6f/Web/super%20revenge/src/mission-control-system/readMe.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
