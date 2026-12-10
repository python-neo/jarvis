from langchain_google_community import GmailToolkit
from langchain_google_community.gmail.utils import build_gmail_service

from .g_auth import get_credentials


def get_gmail_tools () -> list :
    """Create an authenticated Gmail toolkit."""

    api_resource = build_gmail_service (
        credentials = get_credentials ()
    )

    return GmailToolkit (
        api_resource = api_resource
    ).get_tools ()