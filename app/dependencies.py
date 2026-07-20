import structlog
from typing import Dict, Any

from app.config.settings import Settings

logger = structlog.get_logger(__name__)

def setup_dependencies(settings: Settings) -> Dict[str, Any]:
    """
    Initialize all external adapters and internal services.
    Returns a dependency container that will be passed down the stack.
    """
    logger.info("Setting up dependencies")
    container: Dict[str, Any] = {
        "settings": settings,
        # "database": DatabaseAdapter(settings.db_url),
        # "docker": DockerAdapter(),
    }
    return container
