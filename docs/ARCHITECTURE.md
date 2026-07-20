# Architecture Principles

1. **Thin Server, Rich Capabilities**: The core server is just a bootstrapper. All real functionality lives in capabilities.
2. **Business Logic Belongs in Services**: Do not put business logic inside tools or resources.
3. **Adapters Isolate External Systems**: Any interaction with Docker, databases, or the filesystem must go through an adapter.
4. **Capabilities are Transport-Agnostic**: A tool should behave identically whether called via stdio, HTTP, SSE, or WebSockets.
5. **Strict Dependency Direction**: Dependencies flow downward: `Server -> Registry -> Capabilities -> Services -> Adapters -> Infrastructure`.
6. **Extend, Don't Reimplement**: Use the official MCP SDK for protocols. Define application-specific extensions in `protocols/`.
7. **Prefer Composition Over Inheritance**.
8. **Discoverable Capabilities**: Every capability is self-describing and registers its own metadata.

## Canonical Execution Model

Every incoming request must follow this exact execution path:

```text
AI Client
  ↓
Transport
  ↓
Capability Registry
  ↓
Capability
  ↓
Service
  ↓
Adapter
  ↓
Infrastructure
```
