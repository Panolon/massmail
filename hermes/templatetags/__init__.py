# Custom template tags for Hermes
from django import template

register = template.Library()


@register.filter
def statuscolor(status):
    """Return Bootstrap color class based on status"""
    colors = {
        'draft': 'secondary',
        'sending': 'warning',
        'completed': 'success',
        'failed': 'danger',
        'pending': 'secondary',
        'sent': 'success',
    }
    return colors.get(status, 'secondary')
