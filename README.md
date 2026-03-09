<img src="./static/images/logo.png" height="80" alt="Topic Hub">

# TopicHub

A modern discussion forum built with Django, featuring category-based organization, user authentication, and role-based permissions. Created by [Ismael Ait El Kamel](https://github.com/ismaelaek) for educational purposes.

## 📋 Features

## 🚀 Tech Stack

- **Backend**: Django 6.x
- **Database**: MySQL 8.x
- **Frontend**: Django Templates, Tailwind CSS

## 📦 Installation

### Prerequisites

- Python 3.11+
- pip
- virtualenv (recommended)
- Node.js & npm

### Setup Instructions

1. **Clone the repository**

```bash
git clone https://github.com/ismaelaek/topichub.git
cd topichub
```

2. **Create and activate virtual environment**

```bash
# Create virtual environment
python -m venv topic_hub_venv

# Activate on Linux/Mac
source topic_hub_venv/bin/activate

# Activate on Windows
topic_hub_venv\Scripts\activate
```

3. **Install dependencies**

```bash
# Python dependencies
pip install -r requirements.txt

# Node.js dependencies (Tailwind CSS & Flowbite)
npm install
```

4. **Create Database**
   Make sure you have MySQL installed and running.

```bash
mysql -u root -p -e "CREATE DATABASE topic_hub CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;"
```

5. **Run migrations**

```bash
python manage.py migrate
```

6. **Create superuser**

```bash
python manage.py createsuperuser
```

7. **Seed database (Dummy data for testing)**

```bash
python manage.py seed
```

8. **Run development server**

You need to run two terminals:

Terminal 1 (Django):

```bash
python manage.py runserver
```

Terminal 2 (Tailwind CSS):

```bash
npm run dev
```

9. **Access the application**

- Main site: http://127.0.0.1:8000/