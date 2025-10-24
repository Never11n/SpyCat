# Spy Cats Backend API

A FastAPI-based backend system for managing spy cats and their missions. This application allows you to track spy cats, their assignments, and mission targets with full CRUD operations and validations.

## Features

### Spy Cats Management
- Create, read, update, and delete spy cats
- Validate cat breeds using TheCatAPI
- Track cat details: Name, Years of Experience, Breed, and Salary

### Missions & Targets Management
- Create missions with multiple targets in a single request
- Assign cats to missions
- Update mission targets and completion status
- Manage target details: Name, Country, Notes, and Completion status
- Business logic validations for mission operations

## Postman Collection
Here is a Postman collection with each endpoint
[Click here to reach this collection](https://never1n-7189c8b8-4336632.postman.co/workspace/Max's-Workspace~5b7b6c8a-47ec-44d5-8421-eeb8a696fb51/collection/49532541-173cc940-27fe-4cde-8cb4-2feabf7f9ed5?action=share&source=copy-link&creator=49532541
)

## Tech Stack

- **Framework**: FastAPI
- **Database**: PostgreSQL
- **ORM**: SQLModel
- **Validation**: Pydantic
- **Containerization**: Docker

## Prerequisites

- Python 3.12+
- Docker (optional)

## Installation

### Method 1: Using Docker (Recommended)

1. Clone the repository:
```bash
git clone https://github.com/Never11n/SpyCat.git
cd spy-cats-backend
```

2. Build and run with Docker Compose:
```bash
docker-compose up --build
```
The application will be available at http://localhost:8000