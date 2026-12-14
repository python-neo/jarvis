from langchain_google_community import CalendarToolkit
from langchain_google_community.calendar.utils import build_calendar_service

from .lazy_tools import create_lazy_tools


def get_calendar_tools () -> list :
    """Create Calendar tools that authenticate only when invoked."""

    return create_lazy_tools (
        CalendarToolkit,
        "calendar",
        build_calendar_service
    )