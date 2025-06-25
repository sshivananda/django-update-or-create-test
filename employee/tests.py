from django.test import TestCase
from django.db import IntegrityError
from .models import Employee


class EmployeeModelTest(TestCase):

    def test_email_uniqueness_constraint(self):
        """Test that emails are guaranteed to be unique"""
        # Create first employee
        employee1 = Employee.objects.create(
            name="John Doe",
            email="john@example.com",
            is_active=True
        )
        self.assertEqual(employee1.email, "john@example.com")

        # Attempt to create second employee with same email should fail
        with self.assertRaises(IntegrityError):
            Employee.objects.create(
                name="Jane Doe",
                email="john@example.com",  # Same email as employee1
                is_active=False
            )

    def test_different_emails_allowed(self):
        """Test that employees with different emails can be created"""
        # Create first employee
        employee1 = Employee.objects.create(
            name="John Doe",
            email="john@example.com",
            is_active=True
        )

        # Create second employee with different email should succeed
        employee2 = Employee.objects.create(
            name="Jane Smith",
            email="jane@example.com",  # Different email
            is_active=True
        )

        # Both employees should exist
        self.assertEqual(Employee.objects.count(), 2)
        self.assertEqual(employee1.email, "john@example.com")
        self.assertEqual(employee2.email, "jane@example.com")

    def test_employee_string_representation(self):
        """Test the string representation of Employee model"""
        employee = Employee.objects.create(
            name="Test User",
            email="test@example.com",
            is_active=True
        )
        self.assertEqual(str(employee), "Test User (test@example.com)")

    def test_employee_default_values(self):
        """Test default values for Employee model"""
        employee = Employee.objects.create(
            name="Test User",
            email="test@example.com"
            # is_active not specified, should default to True
        )
        self.assertTrue(employee.is_active)
