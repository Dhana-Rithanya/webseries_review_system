from django import template

register = template.Library()

@register.filter
def strip_spaces(value):
    """Strips leading and trailing whitespace from a string."""
    if value is None:
        return ''
    return value.strip()

