# Project Management Tool

A web-based Project Management Tool built using Django.

## Features

- User authentication
- Create and manage projects
- Add project descriptions
- Add team members to projects
- Create tasks
- Assign tasks to users
- Update task status
- Add comments to tasks
- Django Admin panel
- SQLite database

## Technologies Used

- Python
- Django
- HTML
- CSS
- SQLite
- Visual Studio Code

## Project Structure

```text
projectmanagement/
│
├── manage.py
│
├── projectmanagement/
│   ├── settings.py
│   ├── urls.py
│   ├── asgi.py
│   └── wsgi.py
│
├── projects/
│   ├── migrations/
│   ├── templates/
│   │   └── projects/
│   │       └── dashboard.html
│   ├── admin.py
│   ├── apps.py
│   ├── models.py
│   ├── views.py
│   └── urls.py
│
└── db.sqlite3