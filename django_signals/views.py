from .rectangle import Rectangle
import threading

from django.http import HttpResponse
from django.db import transaction

from .signals import (
    sync_demo_signal,
    thread_demo_signal,
    transaction_demo_signal,
)
from .models import SignalLog


# Question 1: Synchronous or asynchronous?
def question_one(request):
    print("Before signal")

    sync_demo_signal.send(sender="question_one")

    print("After signal")

    return HttpResponse(
        "Question 1: Django signals execute synchronously by default. "
        "Check the terminal for execution order."
    )


# Question 2: Same thread?
def question_two(request):
    caller_thread = threading.get_ident()

    print("Caller thread ID:", caller_thread)

    thread_demo_signal.send(sender="question_two")

    return HttpResponse(
        f"Question 2: Caller thread ID: {caller_thread}. "
        "Check the terminal for receiver thread ID."
    )


# Question 3: Same database transaction?
def question_three(request):
    SignalLog.objects.all().delete()

    try:
        with transaction.atomic():

            print(
                "Caller transaction:",
                transaction.get_connection().in_atomic_block
            )

            transaction_demo_signal.send(
                sender="question_three"
            )

            raise Exception("Rollback demonstration")

    except Exception:
        print("Transaction rolled back")

    count = SignalLog.objects.count()

    return HttpResponse(
        f"Question 3: Records remaining after rollback: {count}. "
        "Check the terminal for transaction details."
    )

# Question 4: Custom Rectangle class
def rectangle_view(request):
    rectangle = Rectangle(10, 5)

    result = ""

    for item in rectangle:
        result += str(item) + "\n"

    return HttpResponse(f"<pre>{result}</pre>")