import mcp.types
from app.exceptions import MCPError, ToolExecutionError, ResourceNotFoundError

def map_exception_to_mcp_error(error: Exception) -> mcp.types.CallToolResult:
    """
    Mapping layer to keep the protocol clean and consistent.
    Never expose raw Python exceptions.
    Python Exception -> Domain Exception -> MCP Error -> Client
    """
    if isinstance(error, ToolExecutionError):
        return mcp.types.CallToolResult(isError=True, content=[
            mcp.types.TextContent(type="text", text=f"Tool Execution Failed: {str(error)}")
        ])
    
    # Generic fallback
    return mcp.types.CallToolResult(isError=True, content=[
        mcp.types.TextContent(type="text", text=f"Internal Server Error: {str(error)}")
    ])
