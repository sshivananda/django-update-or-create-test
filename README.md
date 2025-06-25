# Django Update or Create Test

[![Django Tests](https://github.com/sshivananda/django-update-or-create-test/actions/workflows/test.yml/badge.svg)](https://github.com/sshivananda/django-update-or-create-test/actions/workflows/test.yml)
[![Code Quality](https://github.com/sshivananda/django-update-or-create-test/actions/workflows/quality.yml/badge.svg)](https://github.com/sshivananda/django-update-or-create-test/actions/workflows/quality.yml)

A Django project with an Employee model for testing update_or_create functionality and demonstrating email uniqueness constraints.

## Requirements

- Python 3.12.x
- Poetry for dependency management

## Features

- Employee model with unique email constraint
- Comprehensive test suite
- Admin interface for employee management
- Poetry for dependency management

## Setup

### Quick Setup (Automated)

Run the setup script:
```bash
chmod +x setup.sh
./setup.sh
```

### Manual Setup

1. **Install Poetry** (if not already installed):
   ```bash
   curl -sSL https://install.python-poetry.org | python3 -
   ```

   Add Poetry to your PATH:
   ```bash
   export PATH="$HOME/.local/bin:$PATH"
   ```

2. **Install dependencies**:
   ```bash
   poetry install
   ```

3. **Activate the virtual environment**:
   ```bash
   poetry shell
   ```

4. **Run migrations**:
   ```bash
   poetry run python manage.py migrate
   ```

5. **Create a superuser** (optional):
   ```bash
   poetry run python manage.py createsuperuser
   ```

6. **Run the development server**:
   ```bash
   poetry run python manage.py runserver
   ```

### Alternative Commands (without activating shell)

You can run commands directly with Poetry:
```bash
# Run Django commands
poetry run python manage.py <command>

# Run tests
poetry run python manage.py test

# Start development server
poetry run python manage.py runserver
```

## Testing

Run the test suite:
```bash
poetry run python manage.py test
```

Run tests with verbose output:
```bash
poetry run python manage.py test -v 2
```

## Sharing the Project

This project uses Poetry for dependency management, making it easy to share with others:

1. **Clone the repository**
2. **Run the setup script** or follow the manual setup steps above
3. **Poetry will automatically**:
   - Create a virtual environment
   - Install the exact dependency versions from `poetry.lock`
   - Ensure consistent environments across different machines

### Key Files for Sharing

- `pyproject.toml` - Project configuration and dependencies
- `poetry.lock` - Locked dependency versions (commit this to version control)
- `README.md` - Setup and usage instructions
- `setup.sh` - Automated setup script
- `.github/workflows/` - GitHub Actions for CI/CD

## Continuous Integration

This project includes GitHub Actions workflows that automatically:

- **Test Workflow** (`.github/workflows/test.yml`):
  - Runs on Python 3.12
  - Installs dependencies with Poetry
  - Runs Django system checks
  - Executes database migrations
  - Runs the complete test suite

- **Quality Workflow** (`.github/workflows/quality.yml`):
  - Checks Django configuration
  - Verifies no missing migrations
  - Runs on every push and pull request

The workflows ensure code quality and prevent regressions before merging changes.

## Employee Model

The Employee model includes:
- `name`: CharField for employee name
- `email`: EmailField with unique constraint
- `is_active`: BooleanField (defaults to True)

The unique constraint on email ensures no duplicate email addresses can be stored in the database.

## Project Structure

```
├── employee/           # Employee Django app
│   ├── models.py      # Employee model
│   ├── admin.py       # Admin configuration
│   ├── tests.py       # Test suite
│   └── ...
├── testproject/       # Django project settings
├── manage.py          # Django management script
├── pyproject.toml     # Poetry configuration
└── README.md          # This file
```
