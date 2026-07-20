# Enterprise MCP Server Template

> This repository is an opinionated, production-oriented architecture template for building MCP (Model Context Protocol) servers using Python. It focuses on maintainability, extensibility, and engineering practices rather than implementing domain-specific capabilities.

**This project intentionally contains minimal business logic.**

Its purpose is to demonstrate how to structure production-grade MCP servers. Future repositories extend this template with Linux, Docker, Git, Database, and Kubernetes capabilities.

## Overview
This template provides an enterprise-ready Model Context Protocol (MCP) foundation. It is designed to act as a platform for exposing infrastructure operations to AI agents and clients via a standardized communication protocol.

## Features
- **Opinionated & Architecture-first**: Built around a strict, layered architecture.
- **Capability Registry**: A centralized manager for dynamically loading and registering tools, resources, and prompts.
- **Strict Decoupling**: Business logic is isolated from the server layer and external infrastructure is abstracted via adapters.
- **Production-Ready**: Pre-configured with structured logging (`structlog`), health monitoring, dependency injection, and environment configuration.
- **Dockerized**: Ready for production and local development using Docker and Docker Compose.
- **Fast and Modern**: Built with Python 3.11+ and relies on `uv` for blazing fast package management.

## Roadmap

This repository establishes the canonical architecture that will natively evolve into:

```text
This repository
      ↓
Linux MCP
      ↓
Docker MCP
      ↓
Git MCP
      ↓
Database MCP
      ↓
Redis MCP
      ↓
Kubernetes MCP
```

## Getting Started

### Local Development
```bash
# Start development server
make dev

# Run linting
make lint

# Run formatting
make format

# Run tests
make test
```

### Docker
```bash
# Build development image
make docker

# Run the dockerized server
docker run -it simple-mcp-server:dev
```
