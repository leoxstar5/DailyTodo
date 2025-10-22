# Smart Task Tracker

A lightweight Flask application that intelligently organizes your tasks into three categories: Today, Future, and Backlog. Built with Flask, SQLAlchemy, and Bootstrap for a clean, responsive interface.

## Features

- **Smart Task Classification**: Tasks are automatically organized based on their due dates
  - **Today**: Tasks due today (expanded by default)
  - **Future**: Tasks scheduled for future dates
  - **Backlog**: Tasks without a due date
- **Easy Task Management**: Add new tasks with or without due dates
- **Quick Move Actions**: Move tasks between Today and Backlog with a single click
- **Responsive UI**: Clean Bootstrap 5 interface that works on all devices
- **Automated Testing**: Pytest test suite with CI/CD via GitHub Actions

## Tech Stack

- **Backend**: Flask, SQLAlchemy
- **Database**: SQLite
- **Frontend**: Bootstrap 5, Jinja2 templates
- **Testing**: Pytest
- **CI/CD**: GitHub Actions

## Quick Setup

### 1. Create and activate virtual environment

**Windows (PowerShell):**
```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

**macOS/Linux:**
```bash
python -m venv venv
source venv/bin/activate
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Initialize database with sample data

```bash
python db_init.py
```

This creates the database and adds three sample tasks (one in each category).

### 4. Run the application

```bash
python app.py
```

Or use Flask's built-in command:

```bash
flask run
```

Open your browser and navigate to `http://127.0.0.1:5000/`

## Running Tests

Run the test suite with pytest:

```bash
pytest -q
```

For more verbose output:

```bash
pytest -v
```

## How It Works

### Task Classification Logic

- **Today**: Any task with `due_date == today's date`
- **Future**: Any task with `due_date > today's date`
- **Backlog**: Any task with `due_date = NULL`

### Move Actions

- **Move to Today**: Sets the task's `due_date` to today's date
- **Move to Backlog**: Clears the task's `due_date` (sets to NULL)

### Routes

- `GET /` - Main view displaying all tasks organized by category
- `POST /add` - Add a new task (requires `title`, optional `due_date`)
- `POST /move/<id>` - Move a task (requires `action`: `to_today` or `to_backlog`)
- `GET /init` - Development helper to reset database with sample data (**Note**: Remove or secure before production use)

## Project Structure

```
smart-task-tracker/
├── app.py                  # Main Flask application
├── models.py               # SQLAlchemy Task model
├── db_init.py             # Database initialization script
├── templates/
│   └── index.html         # Main UI template
├── static/                # (Optional) Custom CSS/JS
├── requirements.txt       # Python dependencies
├── test_app.py           # Pytest test suite
├── .github/
│   └── workflows/
│       └── ci.yml        # GitHub Actions CI configuration
└── README.md             # This file
```

## Development Notes

- The `/init` route is a convenience endpoint for development that drops and recreates the database with sample data
- **Important**: Remove or secure the `/init` endpoint before deploying to production
- The app uses SQLite for simplicity; consider PostgreSQL or MySQL for production deployments
- Tasks are ordered by `created_at` (ascending) within each category

## CI/CD

This project includes a GitHub Actions workflow that:
- Runs on every push and pull request
- Sets up Python 3.10
- Installs dependencies
- Initializes the database
- Runs the full test suite

## Resume Bullet

> **Smart Task Tracker (Personal Project)** — Built a lightweight Flask app that organizes todos into Today / Future / Backlog with a CI/CD-ready workflow. Implemented automated testing (Pytest), SQLite persistence, and GitHub Actions CI to validate builds and tests. Demonstrates hands-on experience with automation, developer tooling, and process-focused DevOps practices.

## License

This is a personal portfolio project. Feel free to use it as a learning resource or starting point for your own projects.

