import os
from django import template

register = template.Library()

@register.filter
def basename(value):
    """Return just the file name from a path or URL."""
    if not value:
        return ''
    return os.path.basename(str(value))
