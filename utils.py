from django.core.mail import send_mail
from django.conf import settings
import threading

def send_email_async(subject, message, recipient_list):
    t = threading.Thread(
        target=send_mail,
        args=(subject, message, settings.EMAIL_HOST_USER, recipient_list),
        kwargs={'fail_silently': True}
    )
    t.start()

def custom_swapcase(s):
    result = []
    for char in s:
        if char.isupper():
            result.append(char.lower())
        else:
            result.append(char.upper())
    return "".join(result)

def fibonacci_generator(n):
    a, b = 0, 1
    for _ in range(n):
        yield a
        a, b = b, a + b
