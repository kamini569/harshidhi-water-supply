
import os
import json
import logging
import urllib.parse
import urllib.request
import urllib.error

from django.shortcuts import render, redirect
from .models import Order, Contact

logger = logging.getLogger(__name__)


def send_telegram_message(message):
    token = os.environ.get("8986387249:AAF23dEdgSPnGdq4EozGuiFBDb3E1sMozxA")
    chat_id = os.environ.get("5980707306")

    if not token or not chat_id:
        logger.error("Telegram token or chat ID is missing.")
        return False

    url = f"https://api.telegram.org/bot{8986387249:AAF23dEdgSPnGdq4EozGuiFBDb3E1sMozxA}/sendMessage"

    data = urllib.parse.urlencode({
        "chat_id": 5980707306,
        "text": message
    }).encode("utf-8")

    request = urllib.request.Request(
        url,
        data=data,
        method="POST"
    )

    try:
        with urllib.request.urlopen(request, timeout=10) as response:
            result = json.loads(response.read().decode("utf-8"))

            if result.get("ok"):
                logger.info("Telegram notification sent successfully.")
                return True

            logger.error("Telegram API rejected the notification.")
            return False

    except Exception:
        logger.exception("Telegram notification failed.")
        return False


def home(request):
    return render(request, "home.html")


def services(request):
    return render(request, "services.html")


def pricing(request):
    return render(request, "pricing.html")


def order(request):
    if request.method == "POST":
        name = request.POST.get("name")
        mobile = request.POST.get("mobile")
        address = request.POST.get("address")
        service = request.POST.get("service")
        qty = request.POST.get("qty")

        Order.objects.create(
            name=name,
            mobile=mobile,
            address=address,
            service=service,
            quantity=qty
        )

        return redirect("home")

    return render(request, "order.html")


def contact(request):
    if request.method == "POST":
        name = request.POST.get("name")
        mobile = request.POST.get("mobile")
        message = request.POST.get("message")

        Contact.objects.create(
            name=name,
            mobile=mobile,
            message=message
        )

        telegram_message = (
            "New Contact Form Submission\n\n"
            f"Name: {name}\n"
            f"Mobile: {mobile}\n"
            f"Message: {message}"
        )

        send_telegram_message(telegram_message)

        return redirect("home")

    return render(request, "contact.html")
