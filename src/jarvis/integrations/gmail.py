from pathlib import Path

from langchain_google_community import GmailToolkit
from langchain_google_community.gmail.utils import (
    build_gmail_service,
    get_google_credentials,
)

PROJECT_ROOT = Path (__file__).resolve ().parents[3]

CREDENTIALS_DIR = PROJECT_ROOT / "credentials"


def get_gmail_toolkit () -> GmailToolkit:
    credentials = get_google_credentials (
        token_file = str (CREDENTIALS_DIR / "token.json"),
        scopes = [
            "https://www.googleapis.com/auth/gmail.readonly"
        ],
        client_secrets_file = str (
            CREDENTIALS_DIR / "credentials.json"
        )
    )

    api_resource = build_gmail_service (
        credentials = credentials
    )

    return GmailToolkit (
        api_resource = api_resource
    )