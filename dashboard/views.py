from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from orders.models import Order

def admin_required(view):
    def wrapper(request, *args, **kwargs):
        if not request.user.is_authenticated:
            return redirect("login")
        if not request.user.is_staff:
            messages.error(request, "Доступ запрещён.")
            return redirect("orders")
        return view(request, *args, **kwargs)
    return wrapper

@admin_required
def admin_orders(request):
    qs = Order.objects.select_related("user").order_by("-created_at")
    # минимальная фильтрация (потом расширим)
    status = request.GET.get("status")
    if status:
        qs = qs.filter(status=status)
    return render(request, "dashboard/list.html", {"orders": qs, "status": status})

@admin_required
def admin_set_status(request, order_id):
    order = get_object_or_404(Order, id=order_id)
    if request.method == "POST":
        new_status = request.POST.get("status")
        reason = (request.POST.get("cancel_reason") or "").strip()

        if new_status == Order.STATUS_CANCELED and not reason:
            messages.error(request, "При отмене обязательно укажите причину.")
            return redirect("admin_orders")

        order.status = new_status
        order.cancel_reason = reason if new_status == Order.STATUS_CANCELED else ""
        order.save()
        messages.success(request, "Статус обновлён.")
    return redirect("admin_orders")
