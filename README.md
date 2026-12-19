# EventHub Backend Service

A RESTful backend system for managing technology
conferences and webinars.

## Technologies

- Python
- Django 5.x
- Django REST Framework
- SQLite
- Git and GitHub
- Postman

## Features

- Email-based user authentication
- Event and category management
- RESTful CRUD operations
- Optimized ORM queries
- Q objects and F expressions
- Searching, filtering and ordering
- API data validation

## Installation

1. Create and activate a virtual environment.
2. Install the required dependencies:

   pip install -r requirements.txt

3. Apply database migrations:

   python manage.py migrate

4. Create a superuser:

   python manage.py createsuperuser

5. Start the development server:

   python manage.py runserver

## API Endpoints

- /api/
- /api/categories/
- /api/events/
- /api/events/active/
- /api/events/affordable/
- /api/events/over_capacity/

## Author

Ei Thadar Aung

DTI412 - Special Topic in Application Development

Kasem Bundit University