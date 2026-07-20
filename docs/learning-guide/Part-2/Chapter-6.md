# Repository #9 — Simple MCP Server

# Part II — Building an MCP Server

# Chapter 6 — Project Structure

---

# Learning Objectives

By the end of this chapter, you will understand:

* How to organize a production-grade MCP Server project
* Directory layout for scalability and maintainability
* Separation of protocol, business logic, and infrastructure
* Configuration management
* Where Tools, Resources, and Prompts belong
* Testing strategy
* Docker-ready project organization
* How this repository becomes the template for future MCP servers

---

# Position in the Roadmap

```text
Foundation
    │
    ▼
Infrastructure
    │
    ▼
AI Integration
│
├── Local AI Lab ✅
├── AI Tool Calling ✅
└── Simple MCP Server ◀ You are here
        │
        ▼
Infrastructure MCP
│
├── Linux MCP Server
├── Docker MCP Server
├── Git MCP Server
└── Database MCP Server
```

Everything we build from now on will be reused repeatedly.

This repository is **not** just a demo.

It is the **base template** for every future MCP server.

---

# AI Infrastructure Architect Mindset

A beginner creates a project like this:

```text
main.py
utils.py
docker.py
helper.py
test.py
```

After six months:

* 5,000-line `main.py`
* impossible to test
* impossible to extend
* difficult to onboard new developers

---

An AI Infrastructure Architect thinks differently.

Instead of organizing by files, organize by **responsibility**.

Every component has one job.

---

# High-Level Architecture

```text
                    MCP Server

        ┌────────────┼────────────┐

        ▼            ▼            ▼

   Protocol      Business      Infrastructure

        ▼            ▼            ▼

   MCP SDK       Tool Logic    Docker/Linux/API
```

Notice the separation.

The protocol layer should never contain business logic.

---

# Layered Architecture

```text
+--------------------------------+
| Configuration                  |
+--------------------------------+
| MCP Protocol Layer             |
+--------------------------------+
| Tools / Resources / Prompts    |
+--------------------------------+
| Services                       |
+--------------------------------+
| Infrastructure Adapters        |
+--------------------------------+
| External Systems               |
+--------------------------------+
```

Each layer depends only on the layer below it.

---

# Recommended Repository Structure

```text
simple-mcp-server/

│
├── pyproject.toml
├── README.md
├── LICENSE
├── .gitignore
├── .env.example
├── Dockerfile
├── docker-compose.yml
│
├── app/
│   │
│   ├── server.py
│   ├── config.py
│   ├── lifecycle.py
│   │
│   ├── tools/
│   ├── resources/
│   ├── prompts/
│   │
│   ├── services/
│   ├── adapters/
│   ├── models/
│   ├── schemas/
│   ├── utils/
│   │
│   └── logging.py
│
├── tests/
│
├── docs/
│
└── scripts/
```

This structure scales from small projects to enterprise platforms.

---

# Repository Overview

```text
simple-mcp-server

│
├── app/
├── tests/
├── docs/
├── scripts/
└── deployment files
```

Every directory has one responsibility.

---

# app/

This contains the actual application.

```text
app/

server.py

config.py

lifecycle.py

tools/

resources/

prompts/

services/

adapters/

models/

schemas/

utils/
```

---

# server.py

This is the entry point.

Responsibilities:

* Create MCP server
* Register capabilities
* Start server
* Configure lifecycle

It should **not** contain business logic.

Example:

```python
server = MCPServer()

server.register_tools(...)
server.register_resources(...)
server.register_prompts(...)

server.run()
```

Keep it clean.

---

# config.py

Centralized configuration.

Responsibilities:

* Environment variables
* Server settings
* Logging configuration
* Feature flags
* Timeouts

Example:

```text
HOST

PORT

LOG_LEVEL

DEBUG

TRANSPORT
```

Never hardcode configuration inside your tools.

---

# lifecycle.py

Manages application startup and shutdown.

Responsibilities:

```text
Startup

↓

Initialize services

↓

Load configuration

↓

Register capabilities

↓

Ready

↓

Shutdown

↓

Cleanup
```

This keeps initialization logic separate from application logic.

---

# tools/

Contains executable capabilities.

Example:

```text
tools/

docker.py

git.py

filesystem.py

linux.py
```

Each file exposes related tools.

Example:

```python
restart_container()

list_images()

stop_container()
```

No unrelated functionality should live here.

---

# resources/

Contains read-only providers.

Example:

```text
resources/

logs.py

metrics.py

config_files.py

system_info.py
```

These return information but do not modify systems.

---

# prompts/

Contains reusable prompt templates.

Example:

```text
prompts/

docker_analysis.py

security_review.py

release_notes.py
```

Each module provides prompts for common reasoning tasks.

---

# services/

This is where business logic lives.

Example:

```text
services/

docker_service.py

git_service.py

linux_service.py
```

Responsibilities:

* orchestrate workflows
* validate business rules
* call infrastructure adapters
* prepare structured results

The MCP layer calls services—not the infrastructure directly.

---

# adapters/

Adapters communicate with external systems.

Examples:

```text
adapters/

docker_adapter.py

git_adapter.py

filesystem_adapter.py

postgres_adapter.py
```

Responsibilities:

* Docker SDK
* subprocess
* REST APIs
* database drivers
* cloud SDKs

If you change from Docker to Podman, ideally only the adapter changes.

---

# Architecture Flow

```text
Tool

↓

Service

↓

Adapter

↓

Infrastructure
```

Example:

```text
restart_container()

↓

DockerService

↓

DockerAdapter

↓

Docker Engine
```

Each layer has a single responsibility.

---

# models/

Contains internal domain models.

Example:

```text
models/

container.py

repository.py

system.py
```

These represent business concepts used throughout the application.

---

# schemas/

Contains request and response validation models.

Example:

```text
schemas/

tool_inputs.py

tool_outputs.py

resources.py
```

If you're using Pydantic, these classes validate data flowing into and out of your capabilities.

---

# utils/

Shared helper functions.

Examples:

```text
utils/

time.py

paths.py

retry.py

validation.py
```

Avoid putting business logic here.

Utilities should remain generic and reusable.

---

# logging.py

Centralized logging configuration.

Never sprinkle logging setup throughout the codebase.

Example responsibilities:

```text
Console Logging

↓

File Logging

↓

Structured Logs

↓

JSON Logs
```

This becomes increasingly important in production environments.

---

# tests/

Every production repository needs automated tests.

```text
tests/

unit/

integration/

fixtures/

test_tools.py

test_resources.py

test_prompts.py
```

Testing should mirror the application structure.

---

# docs/

Documentation belongs inside the repository.

Example:

```text
docs/

architecture.md

deployment.md

security.md

api.md

development.md
```

Treat documentation as part of the product, not an afterthought.

---

# scripts/

Reusable development scripts.

Examples:

```text
scripts/

format.sh

lint.sh

test.sh

build.sh
```

Automating common tasks improves consistency across the team.

---

# Configuration Files

At the root:

```text
pyproject.toml

Dockerfile

docker-compose.yml

.env.example

README.md
```

These support packaging, dependency management, deployment, and onboarding.

---

# Complete Repository Architecture

```text
                    app/

       ┌────────────┼────────────┐

       ▼            ▼            ▼

   Tools      Resources      Prompts

       │            │            │

       └──────┬─────┴─────┬──────┘
              ▼           ▼

          Services

              │

              ▼

          Adapters

              │

              ▼

     Docker Git Linux Database
```

This layered architecture minimizes coupling and maximizes reuse.

---

# Scaling the Repository

As the project grows:

```text
Simple MCP Server

↓

Linux MCP

↓

Docker MCP

↓

Git MCP

↓

Database MCP

↓

Enterprise AI Platform
```

The same project structure scales naturally.

---

# Integration with Previous Repositories

This structure builds on patterns you've already established:

| Previous Repository         | Reused Concept                                           |
| --------------------------- | -------------------------------------------------------- |
| Python Production Template  | Clean package layout and dependency management           |
| FastAPI Enterprise Template | Layered architecture and configuration                   |
| Docker Production Template  | Containerization and deployment files                    |
| AI Tool Calling             | Separation of tool registration and execution            |
| Event Driven Python         | Service layer orchestration                              |
| Redis Streams Lab           | Event publishing from the service layer when appropriate |

By maintaining a consistent structure, moving between repositories becomes intuitive.

---

# Common Beginner Mistakes

### ❌ Mistake 1

Putting all code in `server.py`.

**Better:** Keep the entry point minimal and delegate work to dedicated modules.

---

### ❌ Mistake 2

Calling Docker, Git, or databases directly from tools.

**Better:** Route requests through the service layer and adapters.

---

### ❌ Mistake 3

Mixing configuration with code.

**Better:** Centralize configuration in `config.py` and environment variables.

---

### ❌ Mistake 4

Using `utils.py` as a dumping ground.

**Better:** Only place truly generic helpers in `utils/`.

---

### ❌ Mistake 5

Skipping tests and documentation until the end.

**Better:** Build them alongside the implementation.

---

# Practical Exercise

Design the folder structure for a **Linux MCP Server** using the template from this chapter.

Identify:

* Which Linux commands belong in `tools/`
* Which system files belong in `resources/`
* Which troubleshooting templates belong in `prompts/`
* Which workflows belong in `services/`
* Which OS interactions belong in `adapters/`

Explain why each belongs in its chosen layer.

---

# Skills Gained

After completing this chapter, you can:

* Organize a production-grade MCP server repository.
* Separate protocol, business logic, and infrastructure.
* Design maintainable project layouts that scale.
* Identify the responsibilities of each major directory.
* Build a reusable template for future MCP servers.

---

# Chapter Summary

A well-structured MCP server is organized around **responsibilities rather than file count**. The protocol layer exposes capabilities, the service layer contains business logic, adapters communicate with external systems, and configuration, logging, tests, and documentation are managed centrally. This layered design produces maintainable, testable, and scalable projects that can serve as templates for increasingly sophisticated MCP servers.

---

# AI Infrastructure Architect Note

This repository structure is intentionally generic because it is **the blueprint for the rest of your roadmap**.

```text
Simple MCP Server
        │
        ├── Linux MCP Server
        ├── Docker MCP Server
        ├── Git MCP Server
        ├── Database MCP Server
        ├── AI Platform SDK
        └── Enterprise AI Infrastructure
```

If you establish a clean architecture here, every future repository will share the same mental model, making it easier to develop, maintain, test, and operate a complete AI infrastructure ecosystem.
