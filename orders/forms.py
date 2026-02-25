from django import forms
from services.models import Service
from .models import Order
import re

RE_FULLNAME = re.compile(r"^[А-Яа-яЁё\s]+$")
RE_PHONE = re.compile(r"^\+7\(\d{3}\)-\d{3}-\d{2}-\d{2}$")

class OrderForm(forms.ModelForm):
    class Meta:
        model = Order
        fields = [
            "full_name","phone","email",
            "address","desired_dt",
            "service","is_other_service","other_service_text",
            "pay_type"
        ]
        widgets = {
            "desired_dt": forms.DateTimeInput(attrs={"type": "datetime-local"})
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields["service"].queryset = Service.objects.order_by("name")
        self.fields["service"].required = False  # потому что может быть "иная услуга"

    def clean_full_name(self):
        v = self.cleaned_data["full_name"].strip()
        if not RE_FULLNAME.match(v):
            raise forms.ValidationError("ФИО: только кириллица и пробелы.")
        return v

    def clean_phone(self):
        v = self.cleaned_data["phone"].strip()
        if not RE_PHONE.match(v):
            raise forms.ValidationError("Телефон в формате +7(XXX)-XXX-XX-XX.")
        return v

    def clean(self):
        cleaned = super().clean()
        is_other = cleaned.get("is_other_service")
        service = cleaned.get("service")
        other_text = (cleaned.get("other_service_text") or "").strip()

        if is_other:
            if not other_text:
                self.add_error("other_service_text", "Опишите, какая услуга нужна.")
        else:
            if not service:
                self.add_error("service", "Выберите вид услуги или отметьте «Иная услуга».")
        return cleaned
