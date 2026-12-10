from langchain_google_community import CalendarToolkit
from langchain_google_community.calendar.utils import build_calendar_service

from .g_auth import get_credentials


def get_calendar_tools () -> list :
    """Create an authenticated Calendar toolkit."""

    api_resource = build_calendar_service (
        credentials = get_credentials ()
    )

    return CalendarToolkit (
        api_resource = api_resource
    ).get_tools ()