# Django Signals and Custom Classes Assignment

## Project Overview
This project demonstrates Django Signals and Custom Classes in Python.

## Topics Covered

### 1. Django Signals
- Q1: Synchronous execution of Django signals.
- Q2: Thread execution of signal receivers.
- Q3: Database transaction behavior and rollback.

### 2. Custom Classes in Python
- Implemented a `Rectangle` class.
- Initialized using `length` and `width`.
- Supports iteration using `__iter__()`.
- Returns length first, followed by width.

## Technologies Used
- Python 3.10
- Django 5.2.20
- SQLite

## Setup Instructions

1. Clone or download this repository.
2. Create and activate a virtual environment.
3. Install dependencies:

   `pip install -r requirements.txt`

4. Apply database migrations:

   `python manage.py migrate`

5. Start the development server:

   `python manage.py runserver`

## Project URLs
- `/q1/` – Synchronous signals
- `/q2/` – Thread execution
- `/q3/` – Transaction rollback
- `/rectangle/` – Rectangle class iteration

## Expected Rectangle Output

```python
{'length': 10}
{'width': 5}
```