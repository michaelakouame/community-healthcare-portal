"""
Template context processor: exposes the logged-in user to all templates.
"""

from __future__ import annotations


def auth_context(request):
    return {
        "auth_user": getattr(request, "user", {}) or {},
    }
