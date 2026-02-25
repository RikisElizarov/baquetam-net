from django.core.management.base import BaseCommand
from django.contrib.auth.models import User

class Command(BaseCommand):
    help = "Create default admin user"

    def handle(self, *args, **kwargs):
        username = "adminka"
        password = "cleanservic"

        user, created = User.objects.get_or_create(username=username)
        user.set_password(password)
        user.is_staff = True
        user.is_superuser = False
        user.save()

        self.stdout.write(
            self.style.SUCCESS("Admin ready: adminka / cleanservic")
        )
