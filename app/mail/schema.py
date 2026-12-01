from typing import Optional
from pydantic import BaseModel, Field

class MailSearch(BaseModel):
    sender: Optional[str] = None
    subject: Optional[str] = None
    date: Optional[str] = Field(default=None, description="YYYY-MM-DD")
    keyword: Optional[str] = None
    seen: Optional[bool] = None

class MailRead(BaseModel):
    uid: str