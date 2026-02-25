from django.core.management.base import BaseCommand
from services.models import Service

class Command(BaseCommand):
    help = "Seed default services"

    def handle(self, *args, **kwargs):
        services = [
            "Общий клининг",
            "Генеральная уборка",
            "Послестроительная уборка",
            "Химчистка мебели",
        ]

        for name in services:
            Service.objects.get_or_create(name=name)

        self.stdout.write(self.style.SUCCESS("Services seeded successfully"))
