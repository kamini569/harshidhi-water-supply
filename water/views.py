
import os
import json
import logging
import urllib.parse
import urllib.request
import urllib.error

from django.shortcuts import render, redirect
from .models import Order, Contact

logger = logging.getLogger(__name__)


# ==========================================
# TELEGRAM NOTIFICATION FUNCTION
# ==========================================

def send_telegram_message(message):

    token = os.environ.get("8986387249:AAF23dEdgSPnGdq4EozGuiFBDb3E1sMozxA")
    chat_id = os.environ.get("5980707306")

    if not token or not chat_id:
        logger.error("Telegram token or chat ID is missing.")
        return False

    url = f"https://api.telegram.org/bot{token}/sendMessage"

    data = urllib.parse.urlencode({
        "chat_id": chat_id,
        "text": message
    }).encode("utf-8")

    request = urllib.request.Request(
        url,
        data=data,
        method="POST"
    )

    try:
        with urllib.request.urlopen(request, timeout=10) as response:

            result = json.loads(
                response.read().decode("utf-8")
            )

            if result.get("ok"):
                logger.info("Telegram notification sent successfully.")
                return True

            logger.error(
                "Telegram API error: %s",
                result.get("description")
            )

            return False

    except urllib.error.HTTPError as error:
        logger.error(
            "Telegram HTTP error: %s",
            error.read().decode("utf-8", errors="replace")
        )
        return False

    except Exception:
        logger.exception("Telegram notification failed.")
        return False


# ==========================================
# HOME PAGE
# ==========================================

def home(request):
    return render(request, "home.html")


# ==========================================
# SERVICES PAGE
# ==========================================

def services(request):
    return render(request, "services.html")


# ==========================================
# PRICING PAGE
# ==========================================

def pricing(request):
    return render(request, "pricing.html")


# ==========================================
# ORDER PAGE
# ==========================================

def order(request):

    if request.method == "POST":

        name = request.POST.get("name", "").strip()
        mobile = request.POST.get("mobile", "").strip()
        address = request.POST.get("address", "").strip()
        service = request.POST.get("service", "").strip()
        qty = request.POST.get("qty", "").strip()

        try:

            new_order = Order.objects.create(
                name=name,
                mobile=mobile,
                address=address,
                service=service,
                quantity=qty
            )

            telegram_message = (
                "🛒 NEW WATER ORDER\n"
                "━━━━━━━━━━━━━━━━━━\n\n"
                f"👤 Customer: {name}\n"
                f"📞 Mobile: {mobile}\n"
                f"📍 Address: {address}\n"
                f"💧 Service: {service}\n"
                f"📦 Quantity: {qty}\n\n"
                f"🆔 Order ID: {new_order.pk}\n"
                "━━━━━━━━━━━━━━━━━━\n"
                "Harshidhi Water Supply"
            )

            send_telegram_message(telegram_message)

            return redirect("home")

        except Exception:
            logger.exception("Order creation failed.")
            return redirect("order")

    return render(request, "order.html")


# ==========================================
# CONTACT PAGE
# ==========================================

def contact(request):

    if request.method == "POST":

        name = request.POST.get("name", "").strip()
        mobile = request.POST.get("mobile", "").strip()
        message = request.POST.get("message", "").strip()

        try:

            new_contact = Contact.objects.create(
                name=name,
                mobile=mobile,
                message=message
            )

            telegram_message = (
                "📩 NEW CONTACT FORM SUBMISSION\n"
                "━━━━━━━━━━━━━━━━━━\n\n"
                f"👤 Name: {name}\n"
                f"📞 Mobile: {mobile}\n"
                f"💬 Message: {message}\n\n"
                f"🆔 Contact ID: {new_contact.pk}\n"
                "━━━━━━━━━━━━━━━━━━\n"
                "Harshidhi Water Supply"
            )

            send_telegram_message(telegram_message)

            return redirect("home")

        except Exception:
            logger.exception("Contact form submission failed.")
            return redirect("contact")

    return render(request, "contact.html")
