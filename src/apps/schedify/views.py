from typing import TypedDict

from django.http import HttpRequest, HttpResponse
from django.shortcuts import render
from django.urls import reverse
from django.views.decorators.http import require_http_methods


class CtaItem(TypedDict):
    label: str
    view_name: str
    url: str


@require_http_methods(["GET"])
def index_view(request: HttpRequest) -> HttpResponse:
    raw_items: list[tuple[str, str]] = [
        ("About", "schedify:about"),
        ("Demo", "schedify:demo"),
    ]
    cta_items: list[CtaItem] = [
        {"label": label, "view_name": view_name, "url": reverse(view_name)}
        for label, view_name in raw_items
    ]

    context: dict[str, list[CtaItem]] = {"cta_items": cta_items}

    return render(request, "schedify/index.html", context)


@require_http_methods(["GET"])
def about_view(request: HttpRequest) -> HttpResponse:
    return render(request, "schedify/about.html")


@require_http_methods(["GET"])
def demo_view(request: HttpRequest) -> HttpResponse:
    return render(request, "schedify/demo.html")


@require_http_methods(["GET", "POST"])
def register_view(request: HttpRequest) -> HttpResponse:
    return render(request, "schedify/register.html")


@require_http_methods(["GET", "POST"])
def login_view(request: HttpRequest) -> HttpResponse:
    return render(request, "schedify/login.html")


@require_http_methods(["GET", "POST"])
def logout_view(request: HttpRequest) -> HttpResponse:
    return render(request, "schedify/logout.html")
