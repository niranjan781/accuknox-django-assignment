
import threading

from django.dispatch import Signal, receiver
from .models import SignalLog


# Create custom signals
sync_demo_signal = Signal()
thread_demo_signal = Signal()
transaction_demo_signal = Signal()


# Question 1: Synchronous execution
@receiver(sync_demo_signal)
def sync_receiver(sender, **kwargs):
    print("Receiver started")
    print("Receiver finished")


# Question 2: Same thread
@receiver(thread_demo_signal)
def thread_receiver(sender, **kwargs):
    print("Receiver thread ID:", threading.get_ident())


# Question 3: Same database transaction
@receiver(transaction_demo_signal)
def transaction_receiver(sender, **kwargs):
    SignalLog.objects.create(
        message="Created by signal receiver"
    )
    print("Database record created by receiver")
