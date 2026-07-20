from pydantic import BaseModel
from typing import List, Optional

class CapabilityMetadata(BaseModel):
    name: str
    version: str
    description: str
    category: str
    tags: List[str] = []
    permissions: List[str] = []
    dependencies: List[str] = []
    transport_compatibility: List[str] = ["stdio", "http", "sse"]
    author: Optional[str] = None
