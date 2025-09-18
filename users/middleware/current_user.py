import threading
from typing import Any

from django.contrib.auth.models import AnonymousUser

_thread_locals = threading.local()


def get_request() -> Any:  # fix annotations
    return getattr(_thread_locals, "request", None)


def get_user() -> Any:  # fix annotations
    request = get_request()
    if not request or not request.user:
        return AnonymousUser()
    return get_request().user


class CurrentUserMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        _thread_locals.request = request
        response = self.get_response(request)
        return response
