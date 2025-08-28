# yourapp/management/commands/populate_users.py

from django.core.management.base import BaseCommand
from django.contrib.auth.hashers import make_password
from api.models import User

class Command(BaseCommand):
    help = 'Populates the database with sample user data'

    def handle(self, *args, **options):
        self.stdout.write("Populating users...")

        users_to_create = [
            {
                'name': 'Admin User',
                'email': 'admin@example.com',
                'password': 'password123',
                'nik': '1234567890123456',
                'role': 'A'
            },
            {
                'name': 'Regular User',
                'email': 'user@example.com',
                'password': 'password123',
                'nik': '9876543210987654',
                'role': 'U'
            },
            {
                'name': 'Regular User2',
                'email': 'user2@example.com',
                'password': 'password123',
                'nik': '9876543210987655',
                'role': 'U'
            }
        ]

        for user_data in users_to_create:
            # Password hashing is handled automatically by your model's save method,
            # but it's good practice to hash it explicitly here for clarity.
            user_data['password'] = make_password(user_data['password'])

            # Check if user already exists
            if not User.objects.filter(email=user_data['email']).exists():
                User.objects.create(**user_data)
                self.stdout.write(self.style.SUCCESS(f"Successfully created user: {user_data['email']}"))
            else:
                self.stdout.write(self.style.WARNING(f"User already exists: {user_data['email']}"))

        self.stdout.write(self.style.SUCCESS("\nUser population complete!"))