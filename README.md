# E-Commerce Web Application

A complete full-stack E-Commerce platform built with Python, Django, PostgreSQL, Docker, and GitHub Actions.

## Features

- **User Module**: Sign up, Login, Profile Management, Password Reset.
- **Product Catalog**: Browsing, searching, filtering by category and price.
- **Cart & Checkout**: Add to cart, update quantities, secure checkout.
- **Order Management**: Order history, admin dashboard, email notifications.
- **Payment Simulation**: Dummy payment gateway integration.
- **API Layer**: REST APIs for products, orders, and cart using DRF.
- **DevOps**: Dockerized application and CI pipeline with GitHub Actions.

## Tech Stack

- **Backend**: Python, Django, Django REST Framework
- **Database**: PostgreSQL
- **Frontend**: Django Templates, Tailwind CSS
- **Containerization**: Docker, Docker Compose
- **CI/CD**: GitHub Actions

## Setup Instructions

### Prerequisites
- Docker & Docker Compose
- Python 3.13+ (for local dev without Docker)

### Running with Docker (Recommended)

1. Clone the repository:
   ```bash
   git clone <repository_url>
   cd ecommerce_app
   ```

2. Build and start the containers:
   ```bash
   docker-compose up --build
   ```

3. Access the application at `http://localhost:8000`.

4. Seed initial data:
   ```bash
   docker-compose exec web python manage.py migrate
   docker-compose exec web python manage.py seed_products
   ```

5. Create a superuser:
   ```bash
   docker-compose exec web python manage.py createsuperuser
   ```

### Running Locally

1. Create a virtual environment and activate it:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

3. Set up environment variables in `.env` (refer to `.env.example` if available, or use defaults).

4. Run migrations and seed data:
   ```bash
   python manage.py migrate
   python manage.py seed_products
   ```

5. Start the server:
   ```bash
   python manage.py runserver
   ```

## API Documentation

The API is available at `http://localhost:8000/api/`.
- Products: `GET /api/products/`
- Cart: `GET /api/cart/`
- Orders: `GET /api/orders/`

## Testing

Run tests using:
```bash
python manage.py test
```
