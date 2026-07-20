import structlog
from typing import List, Dict, Any
from mcp.server import Server

logger = structlog.get_logger(__name__)

class CapabilityRegistry:
    """
    Capability Manager: Responsible for registering, discovering, validating,
    and managing the lifecycle of tools, resources, and prompts.
    """
    def __init__(self, container: Dict[str, Any]):
        self.container = container
        self._tools = {}
        self._resources = {}
        self._prompts = {}
        self._plugins = []

    def bind(self, server: Server):
        """Bind the registered capabilities to the official MCP Server instance."""
        logger.info("Binding capabilities to MCP Server")
        
        @server.list_tools()
        async def list_tools() -> list:
            return [tool.get_schema() for tool in self._tools.values()]
            
        @server.call_tool()
        async def call_tool(name: str, arguments: dict) -> list:
            if name not in self._tools:
                raise ValueError(f"Tool {name} not found")
            tool = self._tools[name]
            return await tool.execute(arguments, self.container)
            
        # TODO: Implement list_resources, read_resource, list_prompts, get_prompt

    def register_tool(self, tool_class):
        logger.debug("Registering tool", tool_name=tool_class.name)
        self._tools[tool_class.name] = tool_class()

    def load_plugins(self):
        """Dynamically load plugins from the plugins directory."""
        pass
