from django import template
from django.utils.timesince import timesince
from django.utils.timezone import now

register = template.Library()

@register.filter(name='diff_for_humans')
def diff_for_humans(value):
    if not value:
        return ""
    
    try:
        current_time = now()
        diff = current_time - value
        seconds = diff.total_seconds()
        
        # If the date is in the future or less than 60 seconds ago
        if seconds < 60:
            return "Just now"
            
        # Get the standard timesince string (e.g., "20 minutes, 5 seconds")
        # and take the first part ("20 minutes")
        result = timesince(value, current_time).split(',')[0]
        
        if "0 minutes" in result:
            return "Just now"
            
        return f"{result} ago"
    except Exception:
        return "Just now"
