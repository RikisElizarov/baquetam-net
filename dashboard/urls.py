from django.urls import path
from . import views

urlpatterns = [
    path("", views.admin_orders, name="admin_orders"),
    path("<int:order_id>/status/", views.admin_set_status, name="admin_set_status"),
]
