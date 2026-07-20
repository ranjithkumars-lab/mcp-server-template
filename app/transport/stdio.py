import mcp.server.stdio
import structlog
from mcp.server import Server

logger = structlog.get_logger(__name__)

async def run_stdio_server(server: Server):
    """
    Run the server using standard input/output transport.
    """
    logger.info("Starting stdio transport")
    async with mcp.server.stdio.stdio_server() as (read_stream, write_stream):
        await server.run(
            read_stream,
            write_stream,
            server.create_initialization_options()
        )
