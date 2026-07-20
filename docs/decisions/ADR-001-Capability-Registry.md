# ADR-001: Capability Registry

## Status
Accepted

## Context
Standard MCP servers often register tools and resources directly onto the server instance. This tightly couples the server to specific capabilities.

## Decision
We introduce a `CapabilityRegistry` (Capability Manager) that acts as an intermediary. Capabilities are registered with the registry, which manages their lifecycle, metadata, and discovery. The registry then binds them to the server instance.

## Consequences
- Decouples server from specific tools/resources.
- Allows for dynamic loading/unloading of plugins.
- Makes the architecture reusable as a platform template.
