from django.urls import path
from . import views

urlpatterns = [
    path("", views.orders_page, name="orders"),
    path("new/", views.create_order, name="order_create"),
]
