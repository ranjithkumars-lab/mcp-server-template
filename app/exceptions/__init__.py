class MCPError(Exception):
    """Base class for all domain exceptions mapped to MCP Errors."""
    pass

class ToolExecutionError(MCPError):
    pass

class ResourceNotFoundError(MCPError):
    pass

class ValidationError(MCPError):
    pass

class PermissionDeniedError(MCPError):
    pass

class AdapterError(MCPError):
    pass

class ServiceError(MCPError):
    pass
