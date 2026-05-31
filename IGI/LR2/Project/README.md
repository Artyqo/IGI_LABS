# Django + React + Bootstrap + PostgreSQL Project

This is a full-stack web application using Django 5 as the backend, React with Bootstrap 5 for the frontend, and PostgreSQL as the database.

## Setup

1. Ensure you have Docker and Docker Compose installed.

2. Clone or navigate to the project directory.

3. Run the following command to build and start the services:

   ```bash
   docker-compose up --build
   ```

4. The application will be available at:
   - Frontend: http://localhost:3000
   - Backend: http://localhost:8000
   - Database: localhost:5432

## Services

- **db**: PostgreSQL database
- **backend**: Django REST API
- **frontend**: React application with Bootstrap

## Development

To run in detached mode:

```bash
docker-compose up -d --build
```

To stop the services:

```bash
docker-compose down
```