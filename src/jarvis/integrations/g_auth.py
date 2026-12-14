import json
from pathlib import Path
from typing import Literal

from google.oauth2.credentials import Credentials
from langchain_google_community.gmail.utils import get_google_credentials

PROJECT_ROOT = Path (__file__).resolve ().parents [3]
CREDENTIALS_DIR = PROJECT_ROOT / "credentials"

SERVICE_SCOPES = {
    "gmail": [
        "https://www.googleapis.com/auth/gmail.readonly",
        "https://www.googleapis.com/auth/gmail.compose",
        "https://www.googleapis.com/auth/gmail.send"
    ],
    "calendar": [
        "https://www.googleapis.com/auth/calendar"
    ],
    "tasks": [
        "https://www.googleapis.com/auth/tasks"
    ]
}


GoogleService = Literal ["gmail", "calendar", "tasks"]


def get_credentials (service : GoogleService) -> Credentials :
    scopes = SERVICE_SCOPES [service]
    token_file = CREDENTIALS_DIR / f"{service}_token.json"
    legacy_token_file = CREDENTIALS_DIR / "token.json"

    if not token_file.exists () and legacy_token_file.exists () :
        legacy_scopes = set (
            json.loads (
                legacy_token_file.read_text (encoding = "utf-8")
            ).get ("scopes", [])
        )

        if set (scopes).issubset (legacy_scopes) :
            credentials = get_google_credentials (
                scopes = scopes,
                token_file = str (legacy_token_file),
                client_secrets_file = str (
                    CREDENTIALS_DIR / "credentials.json"
                )
            )
            token_file.write_text (
                credentials.to_json (),
                encoding = "utf-8"
            )
            return credentials

    return get_google_credentials (
        scopes = scopes,
        token_file = str (token_file),
        client_secrets_file = str (
            CREDENTIALS_DIR / "credentials.json"
        )
    )
