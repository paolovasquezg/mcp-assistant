from googleapiclient.errors import HttpError
from constants import GOOGLE_EMAIL, CALENDAR_SERVICE
from events.schema import CreateEvent, DeleteEvent, ReadEvents
from security import validate_auth
import hashlib
from datetime import datetime
from zoneinfo import ZoneInfo

def create_event(Event: CreateEvent):
    """
    Creates an event in Google Calendar
    
    It receives the following parameters:

        summary: str
        start_date: date (YYYY-MM-DD)
        start_time: time (HH:MM, 24-hour)
        end_date: date (YYYY-MM-DD)
        end_time: time (HH:MM, 24-hour)
        time_zone: str (IANA time zone, default "America/Lima")

    It fails if the exact event already exists
    """

    validate_auth()

    event = {
        "summary": Event.summary,
        "start": {"dateTime": f"{Event.start_date.isoformat()}T{Event.start_time.isoformat('seconds')}", "timeZone": Event.time_zone},
        "end": {"dateTime": f"{Event.end_date.isoformat()}T{Event.end_time.isoformat('seconds')}", "timeZone": Event.time_zone}
    }

    event["id"] = hashlib.sha256(f"{event['summary']}{event['start']['dateTime']}{event['end']['dateTime']}".encode()).hexdigest()

    try:
        return CALENDAR_SERVICE.events().insert(calendarId=GOOGLE_EMAIL, body=event).execute()
    except HttpError as e:
        if e.resp.status != 409:
            raise

        existing = CALENDAR_SERVICE.events().get(calendarId=GOOGLE_EMAIL, eventId=event["id"]).execute()
        if existing.get("status") != "cancelled":
            raise

        return CALENDAR_SERVICE.events().update(calendarId=GOOGLE_EMAIL, eventId=event["id"], body={**event, "status": "confirmed"}).execute()

def delete_event(Event: DeleteEvent):
    """
    Deletes an event in Google Calendar
    
    It receives the following parameters:

        event_id: str | None (default None)
        summary: str
        start_date: date (YYYY-MM-DD)
        start_time: time (HH:MM, 24-hour)
        end_date: date (YYYY-MM-DD)
        end_time: time (HH:MM, 24-hour)

    It fails if the event doesn't exist
    """

    validate_auth()
    
    if Event.event_id is not None:
        event_id = Event.event_id
    else:
        start = f"{Event.start_date.isoformat()}T{Event.start_time.isoformat('seconds')}"
        end = f"{Event.end_date.isoformat()}T{Event.end_time.isoformat('seconds')}"
        event_id = hashlib.sha256(f"{Event.summary}{start}{end}".encode()).hexdigest()

    try:
        return CALENDAR_SERVICE.events().delete(calendarId=GOOGLE_EMAIL, eventId=event_id).execute()
    except HttpError as e:
        raise e

def read_events(Events: ReadEvents):
    """
    Reads events from Google Calendar

    It receives the following parameters:

        start_date: date (YYYY-MM-DD)
        start_time: time (HH:MM, 24-hour)
        end_date: date (YYYY-MM-DD)
        end_time: time (HH:MM, 24-hour)
        time_zone: str (IANA time zone, default "America/Lima")
    """

    validate_auth()

    calendar_events = []
    page_token = None

    tz = ZoneInfo(Events.time_zone)
    time_min = datetime.combine(Events.start_date, Events.start_time, tzinfo=tz).isoformat()
    time_max = datetime.combine(Events.end_date, Events.end_time, tzinfo=tz).isoformat()

    while True:
        result = CALENDAR_SERVICE.events().list(
            calendarId=GOOGLE_EMAIL,
            timeMin=time_min,
            timeMax=time_max,
            singleEvents=True,
            orderBy="startTime",
            maxResults=250,
            pageToken=page_token,
        ).execute()

        calendar_events.extend(result.get("items", []))
        page_token = result.get("nextPageToken")

        if not page_token:
            break
        
    events = []

    for event in calendar_events:
        events.append({
            "id": event["id"],
            "title": event.get("summary", ""),
            "start": event["start"].get("dateTime", event["start"].get("date")),
            "end": event["end"].get("dateTime", event["end"].get("date")),
        })
    
    return events
