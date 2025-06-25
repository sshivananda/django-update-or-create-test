#!/bin/bash

# Django Update or Create Test - Setup Script
# This script helps set up the project for new developers

echo "🚀 Setting up Django Update or Create Test project..."

# Check if Poetry is installed
if ! command -v poetry &> /dev/null; then
    echo "❌ Poetry is not installed. Installing Poetry..."
    curl -sSL https://install.python-poetry.org | python3 -
    export PATH="$HOME/.local/bin:$PATH"
    echo "✅ Poetry installed successfully!"
else
    echo "✅ Poetry is already installed"
fi

# Install dependencies
echo "📦 Installing dependencies..."
poetry install

# Run migrations
echo "🗄️  Running database migrations..."
poetry run python manage.py migrate

# Run tests to verify everything works
echo "🧪 Running tests..."
poetry run python manage.py test

echo ""
echo "🎉 Setup complete! Here's what you can do next:"
echo ""
echo "1. Activate the virtual environment:"
echo "   poetry shell"
echo ""
echo "2. Create a superuser (optional):"
echo "   poetry run python manage.py createsuperuser"
echo ""
echo "3. Start the development server:"
echo "   poetry run python manage.py runserver"
echo ""
echo "4. Run tests:"
echo "   poetry run python manage.py test"
echo ""
echo "5. Access the admin interface at http://127.0.0.1:8000/admin/"
echo ""
echo "📚 For more information, see README.md"
