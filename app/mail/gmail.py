from constants import GMAIL_PASS, AUTH_EMAIL, GOOGLE_EMAIL
from security import validate_auth
from mail.schema import MailSearch, MailRead
from mail.funcs import search
from imap_tools import MailBox, AND


def search_emails(Params: MailSearch):
    """
    Searchs emails from Google Gmail

    It receives the following parameters:

        sender: str | None (default None)
        subject: str | None (default None)
        date: date | None (YYYY-MM-DD, default None)
        keyword: str | None (default None)
        seen: bool | None (default None)
    """

    validate_auth()

    emails = []

    criteria = search(sender=Params.sender, subject=Params.subject, 
                    date=Params.date, seen=Params.seen,
                    keyword=Params.keyword)
    
    with MailBox(AUTH_EMAIL).login(GOOGLE_EMAIL, GMAIL_PASS) as mb:

        for email in mb.fetch(criteria, mark_seen=False, limit=50, reverse=True):
            email = {"uid": email.uid, "date": email.date, "from": email.from_, "subject": email.subject, "preview": email.text[:50] or email.html[:50]}
            emails.append(email)
    
    return emails

def read_email(Params: MailRead):
    """
    It read a specific email from Google Gmail

    It receives the following parameters:

        uid: str
    """

    validate_auth()

    with MailBox(AUTH_EMAIL).login(GOOGLE_EMAIL, GMAIL_PASS) as mb:
        for email in mb.fetch(AND(uid=Params.uid), mark_seen=False):
            return {
                "uid": email.uid,
                "date": email.date,
                "from": email.from_,
                "to": email.to,
                "subject": email.subject,
                "text": email.text or email.html,
                "attachments": [a.filename for a in email.attachments],
            }
    return None

