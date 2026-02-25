from django.db import models
from django.contrib.auth.models import User
from services.models import Service

class Order(models.Model):
    STATUS_NEW = "NEW"
    STATUS_IN_WORK = "IN_WORK"
    STATUS_DONE = "DONE"
    STATUS_CANCELED = "CANCELED"

    STATUS_CHOICES = (
        (STATUS_NEW, "Новая"),
        (STATUS_IN_WORK, "В работе"),
        (STATUS_DONE, "Выполнено"),
        (STATUS_CANCELED, "Отменено"),
    )

    PAY_CASH = "CASH"
    PAY_CARD = "CARD"
    PAY_CHOICES = (
        (PAY_CASH, "Наличные"),
        (PAY_CARD, "Банковская карта"),
    )

    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name="orders")

    full_name = models.CharField(max_length=120)
    phone = models.CharField(max_length=20)
    email = models.EmailField()

    address = models.CharField(max_length=255)
    desired_dt = models.DateTimeField()

    service = models.ForeignKey(Service, on_delete=models.PROTECT, null=True, blank=True)
    is_other_service = models.BooleanField(default=False)
    other_service_text = models.CharField(max_length=255, blank=True)

    pay_type = models.CharField(max_length=10, choices=PAY_CHOICES)

    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default=STATUS_NEW)
    cancel_reason = models.TextField(blank=True)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Order#{self.id} {self.full_name} {self.status}"
