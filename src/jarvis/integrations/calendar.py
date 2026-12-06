from pathlib import Path

from langchain_google_community import CalendarToolkit
from langchain_google_community.calendar.utils import (
    build_calendar_service,
    get_google_credentials,
)

PROJECT_ROOT = Path (__file__).resolve ().parents[3]

CREDENTIALS_DIR = PROJECT_ROOT / "credentials"


CALENDAR_SCOPES = [
    "https://www.googleapis.com/auth/calendar"
]


def get_calendar_toolkit () -> CalendarToolkit :
    """Create an authenticated Google Calendar toolkit."""

    credentials = get_google_credentials (
        token_file = str (
            CREDENTIALS_DIR / "calendar_token.json"
        ),
        scopes = [
            "https://www.googleapis.com/auth/calendar"
        ],
        client_secrets_file = str (
            CREDENTIALS_DIR / "credentials.json"
        )
    )

    api_resource = build_calendar_service (
        credentials = credentials
    )

    return CalendarToolkit (
        api_resource = api_resource
    )


def get_calendar_tools () :
    """Return the allowed Google Calendar tools."""

    toolkit = get_calendar_toolkit ()

    return toolkit.get_tools ()