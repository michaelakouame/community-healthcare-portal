from django import template

register = template.Library()

@register.filter
def day_name(n):
    days = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
    try:
        return days[int(n)]
    except (TypeError, ValueError, IndexError):
        return str(n)
