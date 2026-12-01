import datetime
from imap_tools import AND

def search(sender=None, subject=None, date=None, seen=None, keyword=None):
    filters = {}
    if sender:
        filters["from_"] = sender
    if subject:
        filters["subject"] = subject
    if date:
        filters["date_gte"] = datetime.date.fromisoformat(date)
    if seen is not None:
        filters["seen"] = seen
    if keyword:
        filters["text"] = keyword

    return AND(**filters) if filters else "ALL"