from langchain_google_community import TasksToolkit
from langchain_google_community.tasks.utils import build_tasks_service

from .lazy_tools import create_lazy_tools


def get_tasks_tools () -> list :
    """Create Tasks tools that authenticate only when invoked."""

    return create_lazy_tools (
        TasksToolkit,
        "tasks",
        build_tasks_service
    )