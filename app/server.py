import asyncio
import structlog
from mcp.server import Server

from app.config.settings import get_settings, Settings
from app.capability_registry import CapabilityRegistry
from app.dependencies import setup_dependencies
from app.lifecycle import ServerLifecycle
from app.transport.stdio import run_stdio_server

logger = structlog.get_logger(__name__)

async def bootstrap() -> tuple[Server, Settings, ServerLifecycle]:
    """
    Explicit Boot Sequence:
    Load Config -> Initialize Logging -> Initialize Dependencies -> 
    Initialize Registry -> Load Plugins -> Register Capabilities -> 
    Initialize Transport -> Run Lifecycle -> Ready
    """
    # 1. Load Config
    settings = get_settings()
    logger.info("Initializing Enterprise MCP Server", env=settings.environment)

    # 2. Initialize Dependencies
    container = setup_dependencies(settings)

    # 3. Setup Lifecycle Hooks
    lifecycle = ServerLifecycle(container)
    await lifecycle.initialize()

    # 4. Initialize Registry
    registry = CapabilityRegistry(container)

    # 5. Load Plugins & Register Capabilities
    registry.load_plugins()

    # 6. Initialize Server and Bind Registry
    server = Server(settings.mcp_server_name)
    registry.bind(server)

    # 7. Execute Startup
    await lifecycle.startup()
    
    return server, settings, lifecycle

async def main():
    server, settings, lifecycle = await bootstrap()
    
    try:
        # 8. Ready and Initialize Transport
        logger.info("Starting transport", transport=settings.mcp_transport)
        await lifecycle.ready()
        
        if settings.mcp_transport == "stdio":
            await run_stdio_server(server)
        else:
            raise NotImplementedError(f"Transport {settings.mcp_transport} not yet implemented")

    except Exception as e:
        logger.error("Server encountered a fatal error", error=str(e))
        raise
    finally:
        # 9. Graceful Shutdown
        await lifecycle.shutdown()
        await lifecycle.cleanup()

if __name__ == "__main__":
    asyncio.run(main())
