import threading
from collections.abc import Callable
from typing import Any

from langchain_core.tools import BaseTool, StructuredTool

from .g_auth import GoogleService, get_credentials


def create_lazy_tools (
        toolkit_class : type, 
        service : GoogleService,
        build_service : Callable [..., Any]
    ) -> list [StructuredTool] :
    """Create tool definitions without authenticating until a tool is run."""

    toolkit_method = toolkit_class.get_tools
    tool_classes = [
        toolkit_method.__globals__ [name]
        for name in toolkit_method.__code__.co_names
        if isinstance (
            toolkit_method.__globals__.get (name),
            type
        )
        and issubclass (
            toolkit_method.__globals__ [name],
            BaseTool
        )
    ]
    service_tools : dict [str, BaseTool] = {}
    service_tools_lock = threading.Lock ()

    def get_service_tool (tool_name : str) -> BaseTool :
        with service_tools_lock :
            if not service_tools :
                api_resource = build_service (
                    credentials = get_credentials (service)
                )
                tools = toolkit_class (
                            api_resource = api_resource
                        ).get_tools ()
                service_tools [tool_name] = next (
                    tool
                    for tool in tools
                    if tool.name == tool_name
                )

            return service_tools [tool_name]

    tools = []

    for tool_class in tool_classes :
        prototype = tool_class.model_construct (api_resource = None)
        name = prototype.name
        description = prototype.description
        args_schema = prototype.get_input_schema ()

        def invoke_tool (
            tool_name : str = name,
            **arguments : Any
        ) -> Any :
            return get_service_tool (tool_name).invoke (arguments)

        tools.append (
            StructuredTool.from_function (
                func = invoke_tool,
                name = name,
                description = description,
                args_schema = args_schema
            )
        )

    return tools
