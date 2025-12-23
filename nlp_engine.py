# nlp_engine.py
from datetime import timedelta
from django.utils.timezone import now

def parse_natural_query(text):
    filters = {}

    text = text.lower()

    if "active" in text:
        filters["is_active"] = True

    if "inactive" in text:
        filters["is_active"] = False

    if "last 7 days" in text:
        filters["date_joined__gte"] = now() - timedelta(days=7)

    if "last 30 days" in text:
        filters["date_joined__gte"] = now() - timedelta(days=30)

    return filters
