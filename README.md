# 📚 Library Management System
## 📖 Project Overview

The **Library Management System** is a web-based application developed using Python and Django with MySQL as the database.

The application simplifies library management by allowing users to maintain book records, monitor book availability, and perform essential book management operations through a user-friendly interface.

## 🎯 Project Objectives

- Simplify library record management.
- Reduce manual record-keeping.
- Maintain accurate book information.
- Improve book searching and management.
- Provide an organized library management system.

## 🛠️ Technologies Used

| Technology | Purpose                   |
| ---------- | ------------------------- |
| Python     | Backend programming       |
| Django     | Web application framework |
| MySQL 8.4  | Database management       |
| HTML       | Web page structure        |
| CSS        | Styling                   |
| Bootstrap  | Responsive UI             | |

## ✨ Key Features

### 📕 Book Management

- Add new books.
- View all available books.
- Update existing book details.
- Delete book records.

### 🔍 Search Functionality

- Search books using book details.
- Display matching book records.
- Handle books that are not found.

### 📦 Stock Management

- Maintain book copy information.
- Track book availability.
- Update book records.

### 🎨 User Interface

- Simple and user-friendly interface.
- Responsive page layouts.
- Easy navigation between pages.


## ⚙️ Installation and Setup

Follow these steps to run the project locally.

### 1. Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### 2. Navigate to the Project Directory

```bash
cd LibraryManagement
```

### 3. Create a Virtual Environment (Recommended)

```bash
python -m venv venv
```

Activate it on Windows:

```bash
venv\Scripts\activate
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure Environment Variables

Create a `.env` file in the project root directory.

Configure your local MySQL credentials:

```text
SECRET_KEY=your-secret-key
DEBUG=True
DB_NAME=your_database_name
DB_USER=your_mysql_username
DB_PASSWORD=your_mysql_password
DB_HOST=localhost
DB_PORT=3306
```

### 6. Apply Database Migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

### 7. Create Superuser (Optional)

```bash
python manage.py createsuperuser
```

### 8. Start the Development Server

```bash
python manage.py runserver
```

### 9. Open the Application

Visit:

```text
http://127.0.0.1:8000/
```


## 🚀 Future Enhancements

- User registration and authentication.
- Book issue and return functionality.
- Student borrowing history.
- Automatic fine calculation.
- Book category management.
- Admin dashboard and reports.

## 🎓 Learning Outcomes

Through this project, I gained practical experience in:

- Developing web applications using Django.
- Performing CRUD operations.
- Integrating Django with MySQL.
- Handling HTTP requests and responses.
- Creating dynamic HTML templates.
- Implementing search and data validation.
- Organizing a full-stack project.

## 👩‍💻 Author

**Aspiring Python Full Stack Developer**

Developed as part of my Python Full Stack learning journey.
