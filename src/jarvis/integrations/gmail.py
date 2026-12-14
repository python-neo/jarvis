from langchain_google_community import GmailToolkit
from langchain_google_community.gmail.utils import build_gmail_service

from .lazy_tools import create_lazy_tools


def get_gmail_tools () -> list :
    """Create Gmail tools that authenticate only when invoked."""

    return create_lazy_tools (
        GmailToolkit,
        "gmail",
        build_gmail_service
    )