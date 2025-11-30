# PARFILO

PARFILO is a COD-affiliate web platform where external sellers (affiliates) place orders on behalf of their customers.

## Project Structure

- `parfilo/`: Main Django project directory.
- `users/`: Django app for user management, authentication, and seller profiles.
- `catalog/`: Django app for managing products, categories, and stores.
- `orders/`: Django app for order management and related workflows.
- `accounting/`: Django app for handling financial records and payouts.
- `core/`: Django app for core functionality, including management commands and dashboard views.
- `templates/`: Directory for Django's server-rendered HTML templates.

## Getting Started

This project is fully containerized using Docker and Docker Compose.

### Prerequisites

- Docker
- Docker Compose

### Setup

1.  **Clone the repository:**
    ```bash
    git clone <repository-url>
    cd parfilo
    ```

2.  **Create the environment file:**
    Create a `.env` file in the project root and add the following environment variables.

    ```env
    DEBUG=True
    SECRET_KEY='a-secure-secret-key-for-development'
    DATABASE_URL='postgres://user:password@db:5432/parfilo'
    ```

3.  **Build and run the application:**
    ```bash
    docker-compose up --build
    ```
    This command will build the Docker images, start the services, and launch the application. The web server will be available at `http://localhost:8000`.

4.  **Apply database migrations:**
    In a separate terminal, run the following command to apply the initial database migrations:
    ```bash
    docker-compose exec web python manage.py migrate
    ```

5.  **Create user groups and permissions:**
    Run the custom management command to create the necessary user groups and assign their permissions:
    ```bash
    docker-compose exec web python manage.py setup_groups
    ```

6.  **Create a superuser:**
    To access the Django Admin dashboard, create a superuser:
    ```bash
    docker-compose exec web python manage.py createsuperuser
    ```
    Follow the prompts to create your admin account. You can then access the admin dashboard at `http://localhost:8000/admin`.

## Running Tests

To run the unit and integration tests, use the following command:
```bash
docker-compose exec web python manage.py test
```
