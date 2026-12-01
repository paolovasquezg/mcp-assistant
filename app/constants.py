from google.oauth2 import service_account
from googleapiclient.discovery import build
from dotenv import load_dotenv
import os

load_dotenv()

CALENDAR_SCOPES = ["https://www.googleapis.com/auth/calendar"]

GOOGLE_EMAIL = os.getenv("GOOGLE_EMAIL", "default@gmail.com")

URL = os.getenv("URL")
CLIENT_ID = os.getenv("CLIENT_ID")
CLIENT_SECRET = os.getenv("CLIENT_SECRET")
GIT_USER = os.getenv("GIT_USER")
MCP_KEY = os.getenv("MCP_KEY")

#GOOGLE CALENDAR
CALENDAR_CREDENTIALS = service_account.Credentials.from_service_account_file("google-account.json", scopes=CALENDAR_SCOPES)
CALENDAR_SERVICE = build("calendar", "v3", credentials=CALENDAR_CREDENTIALS)

#GOOGLE GMAIL
AUTH_EMAIL = "imap.gmail.com"
GMAIL_PASS= os.getenv("GMAIL_PASS")
