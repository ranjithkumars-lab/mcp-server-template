from typing import Protocol, Any, Dict, List

class Capability(Protocol):
    name: str
    version: str
    description: str

    def get_schema(self) -> dict:
        ...

    async def execute(self, arguments: dict, container: Dict[str, Any]) -> Any:
        ...

class Adapter(Protocol):
    async def connect(self):
        ...

    async def disconnect(self):
        ...

class Service(Protocol):
    pass

class Transport(Protocol):
    async def start(self):
        ...

    async def stop(self):
        ...
