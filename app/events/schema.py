from typing import Optional
from datetime import date, time
from pydantic import BaseModel, Field

class CreateEvent(BaseModel):
    summary: str
    start_date: date = Field(description="YYYY-MM-DD")
    start_time: time = Field(description="HH:MM, 24-hour")
    end_date: date = Field(description="YYYY-MM-DD")
    end_time: time = Field(description="HH:MM, 24-hour")
    time_zone: str = Field("America/Lima", description="IANA time zone, e.g. America/Lima")

class DeleteEvent(BaseModel):
    event_id: Optional[str] = None
    summary: str
    start_date: date = Field(description="YYYY-MM-DD")
    start_time: time = Field(description="HH:MM, 24-hour")
    end_date: date = Field(description="YYYY-MM-DD")
    end_time: time = Field(description="HH:MM, 24-hour")

class ReadEvents(BaseModel):
    start_date: date = Field(description="YYYY-MM-DD")
    start_time: time = Field(description="HH:MM, 24-hour")
    end_date: date = Field(description="YYYY-MM-DD")
    end_time: time = Field(description="HH:MM, 24-hour")
    time_zone: str = Field("America/Lima", description="IANA time zone, e.g. America/Lima")
