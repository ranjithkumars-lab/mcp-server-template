import structlog
from typing import Dict, Any

logger = structlog.get_logger(__name__)

class ServerLifecycle:
    """Manages the 5 phases of the MCP server lifecycle."""
    
    def __init__(self, container: Dict[str, Any]):
        self.container = container

    async def initialize(self):
        """Pre-startup initialization, logging setup, etc."""
        logger.info("Lifecycle: Initialize")

    async def startup(self):
        """Connect adapters, warm up caches."""
        logger.info("Lifecycle: Startup")

    async def ready(self):
        """Signal readiness just before transport begins listening."""
        logger.info("Lifecycle: Ready")

    async def shutdown(self):
        """Stop accepting requests, drain queues."""
        logger.info("Lifecycle: Shutdown")

    async def cleanup(self):
        """Close connections and clean up resources."""
        logger.info("Lifecycle: Cleanup")
