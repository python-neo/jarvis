from langchain_google_community import TasksToolkit
from langchain_google_community.tasks.utils import build_tasks_service

from .g_auth import get_credentials


def get_tasks_tools () -> list :
    """Create an authenticated Tasks toolkit."""

    api_resource = build_tasks_service (
        credentials = get_credentials ()
    )

    return TasksToolkit (
        api_resource = api_resource
    ).get_tools ()