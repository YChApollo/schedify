from typing import TypedDict

from django.http import HttpRequest
from django.urls import reverse


class NavbarItem(TypedDict):
    label: str
    view_name: str
    url: str
    is_active: bool


def navbar_items(request: HttpRequest) -> dict[str, list[NavbarItem]]:
    current_view_name: str = (
        request.resolver_match.view_name if request.resolver_match else ""
    )

    raw_items: list[tuple[str, str]] = [
        ("Courses", "courses:index"),
        # ("Assistant", "assistant:index"),
        # ("Tasks", "tasks:index"),
    ]

    items: list[NavbarItem] = [
        {
            "label": label,
            "view_name": view_name,
            "url": reverse(view_name),
            "is_active": view_name == current_view_name,
        }
        for label, view_name in raw_items
    ]

    return {"navbar_items": items}
