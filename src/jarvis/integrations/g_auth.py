from pathlib import Path

from google.oauth2.credentials import Credentials
from langchain_google_community.gmail.utils import get_google_credentials

PROJECT_ROOT = Path (__file__).resolve ().parents [3]
CREDENTIALS_DIR = PROJECT_ROOT / "credentials"

SCOPES = [
    "https://www.googleapis.com/auth/gmail.readonly",
    "https://www.googleapis.com/auth/gmail.compose",
    "https://www.googleapis.com/auth/gmail.send",

    "https://www.googleapis.com/auth/calendar",

    "https://www.googleapis.com/auth/tasks"
]

def get_credentials () -> Credentials :
    credentials = get_google_credentials (
        scopes = SCOPES,
        token_file = str (
            CREDENTIALS_DIR / "token.json"
        ),
        client_secrets_file = str (
            CREDENTIALS_DIR / "credentials.json"
        )
    )

    return credentials