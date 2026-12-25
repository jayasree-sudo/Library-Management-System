# Library Management System

## About the Project
The Library Management System is a web-based application developed using Python and Django. It helps manage library operations, including book records, book availability and book searches.

## Technologies Used
- Python
- Django
- MySQL 8.4
- HTML5
- CSS3
- Bootstrap
- JavaScript

## Features
- Add new books
- View all book details
- Update book information
- Delete book records
- Search books
- Manage book copies
- Check book availability

## Project Structure

- `manage.py` - Django management file
- `library_app/` - Main Django application
- `templates/` - HTML templates
- `static/` - CSS, JavaScript and images
- `requirements.txt` - Project dependencies

## Installation and Setup

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### 2. Navigate to the project folder

```bash
cd LibraryManagement
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure the database

Create a `.env` file and configure your MySQL database credentials.

### 5. Apply migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

### 6. Run the development server

```bash
python manage.py runserver
```

Open your browser:

`http://127.0.0.1:8000/`

## Future Enhancements
- User authentication
- Book issue and return management
- Fine calculation
- Student borrowing history

## Author
Python Full Stack Developer (Aspiring)