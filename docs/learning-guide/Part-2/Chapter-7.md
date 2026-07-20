# Repository #9 — Simple MCP Server

# Part II — Building an MCP Server

# Chapter 7 — Python MCP SDK

---

# Learning Objectives

By the end of this chapter, you will understand:

* What the Python MCP SDK is
* Why an SDK is needed
* The core components of the SDK
* How an MCP server is created
* How Tools, Resources, and Prompts are registered
* The lifecycle of an MCP server
* Best practices for building production-ready MCP servers
* How this SDK will be used throughout the remaining repositories

---

# AI Infrastructure Architect Mindset

In the previous chapters, you learned the **architecture** and the **protocol**.

Now comes the implementation.

Think of the relationship like this:

```text
MCP Specification

        │

        ▼

Python MCP SDK

        │

        ▼

Your MCP Server
```

The **specification** defines the rules.

The **SDK** helps you implement those rules correctly.

---

# What is the Python MCP SDK?

The Python MCP SDK is the official library for building MCP servers in Python.

It provides the building blocks for:

* Creating an MCP server
* Registering tools
* Registering resources
* Registering prompts
* Handling protocol communication
* Managing sessions
* Running transports such as **stdio** and **Streamable HTTP**

Without the SDK, you would have to implement the protocol yourself.

---

# Why Use the SDK?

Imagine building HTTP without a web framework.

You would need to manually implement:

* HTTP parsing
* Headers
* Status codes
* Connections
* Error handling

Similarly, implementing MCP manually would require handling:

* JSON-RPC messages
* Capability discovery
* Session lifecycle
* Tool invocation
* Resource access
* Prompt registration
* Error responses

The SDK provides these capabilities so you can focus on your business logic.

---

# Architecture

```text
                 User

                   │

                   ▼

            AI Client

                   │

              MCP Protocol

                   │

                   ▼

          Python MCP SDK

                   │

        ┌──────────┼──────────┐

        ▼          ▼          ▼

     Tools     Resources    Prompts

                   │

                   ▼

              Services

                   │

                   ▼

        Docker Linux Git Database
```

The SDK sits between the protocol and your application code.

---

# Installing the SDK

Create a virtual environment and install the SDK:

```bash
python -m venv .venv

# Linux/macOS
source .venv/bin/activate

# Windows
.venv\Scripts\activate

pip install "mcp[cli]"
```

Using `mcp[cli]` installs the core SDK along with useful development tooling.

---

# Creating a Minimal MCP Server

The current SDK makes it straightforward to define a server.

```python
from mcp.server.fastmcp import FastMCP

mcp = FastMCP("Simple MCP Server")
```

At this point, you have created an MCP server object.

It doesn't expose any capabilities yet.

---

# Registering a Tool

The SDK provides decorators for registering capabilities.

```python
from mcp.server.fastmcp import FastMCP

mcp = FastMCP("Simple MCP Server")


@mcp.tool()
def add(a: int, b: int) -> int:
    """Add two numbers."""
    return a + b
```

The `@mcp.tool()` decorator registers the function as an MCP Tool.

The client can discover and invoke it through the protocol.

---

# Registering a Resource

Resources expose read-only information.

```python
from mcp.server.fastmcp import FastMCP

mcp = FastMCP("Simple MCP Server")


@mcp.resource("config://version")
def version() -> str:
    return "1.0.0"
```

Resources allow clients to retrieve structured information without modifying the system.

---

# Registering a Prompt

Prompts provide reusable instructions for the AI.

```python
from mcp.server.fastmcp import FastMCP

mcp = FastMCP("Simple MCP Server")


@mcp.prompt()
def summarize_logs(logs: str) -> str:
    return f"Summarize the following logs:\n\n{logs}"
```

Clients can request this prompt and use it as part of their reasoning workflow.

---

# Running the Server

For local development, a stdio server is common.

```python
from mcp.server.fastmcp import FastMCP

mcp = FastMCP("Simple MCP Server")

# Register tools/resources/prompts...

if __name__ == "__main__":
    mcp.run()
```

The SDK handles:

* initialization
* capability registration
* request handling
* responses
* shutdown

---

# Recommended Repository Integration

```text
app/

├── server.py
├── config.py
│
├── tools/
├── resources/
├── prompts/
│
├── services/
├── adapters/
│
└── models/
```

Only `server.py` should directly create the `FastMCP` instance.

Everything else should remain modular.

---

# Recommended Flow

```text
server.py

↓

Create FastMCP

↓

Register Tools

↓

Register Resources

↓

Register Prompts

↓

Run Server
```

Notice that business logic still lives elsewhere.

---

# Business Logic Separation

Avoid this:

```text
Tool

↓

Docker SDK

↓

Done
```

Instead:

```text
Tool

↓

Service

↓

Adapter

↓

Docker SDK
```

Example:

```python
@mcp.tool()
def restart_container(name: str):
    return docker_service.restart(name)
```

The tool is only an entry point.

The service performs the work.

---

# Capability Registration

The server starts with no capabilities.

During startup:

```text
Create Server

↓

Register Tool A

↓

Register Tool B

↓

Register Resource A

↓

Register Prompt A

↓

Server Ready
```

This makes capabilities discoverable to clients.

---

# Enterprise Example

Imagine a Docker MCP Server.

```text
Docker MCP Server

│

├── restart_container()

├── stop_container()

├── list_images()

├── container_logs()

└── analyze_logs()
```

Internally:

```text
FastMCP

↓

Tool

↓

DockerService

↓

DockerAdapter

↓

Docker Engine
```

Clients never interact directly with the Docker SDK.

---

# Lifecycle

```text
Application Starts

↓

Load Configuration

↓

Create FastMCP

↓

Register Capabilities

↓

Start Transport

↓

Handle Requests

↓

Shutdown

↓

Cleanup
```

This lifecycle is consistent across all future MCP servers.

---

# Error Handling

The SDK helps return structured protocol errors rather than raw exceptions.

Your responsibility is to:

* validate inputs
* catch infrastructure errors
* return meaningful messages
* log failures for operators

For example, if a container does not exist, the server should return a structured error that the client can interpret, rather than exposing an internal stack trace.

---

# Scaling the Design

Today's server:

```text
Simple MCP Server
```

Future roadmap:

```text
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

Each repository will reuse the same SDK patterns.

---

# Integration with Previous Repositories

| Repository                  | Contribution                                        |
| --------------------------- | --------------------------------------------------- |
| Python Production Template  | Packaging, dependency management, project structure |
| Async Python Lab            | Async programming concepts used by MCP servers      |
| FastAPI Enterprise Template | Service layering and configuration management       |
| AI Tool Calling             | Tool concepts now exposed through MCP               |
| Docker Production Template  | Containerizing and deploying MCP servers            |

The SDK becomes the bridge between the protocol you learned in Part I and the production implementations you'll build in the rest of this repository.

---

# Common Beginner Mistakes

### ❌ Mistake 1

Putting all business logic inside decorated tool functions.

**Better:** Keep tools thin and delegate to services.

---

### ❌ Mistake 2

Creating one massive server module.

**Better:** Split capabilities into dedicated `tools/`, `resources/`, and `prompts/` packages.

---

### ❌ Mistake 3

Hardcoding configuration.

**Better:** Load configuration from environment variables and a centralized configuration module.

---

### ❌ Mistake 4

Returning inconsistent data structures.

**Better:** Return predictable, validated outputs so AI clients can reliably consume results.

---

### ❌ Mistake 5

Treating the SDK as the architecture.

**Better:** The SDK is a library. Your architecture—layers, services, adapters, testing, and observability—remains your responsibility.

---

# Practical Exercise

Create a new project using the repository structure from Chapter 6.

Implement:

* One Tool: `echo(message)`
* One Resource: `config://version`
* One Prompt: `summarize_text(text)`

Keep all business logic outside `server.py`, even if it's minimal. This establishes the architectural discipline you'll use throughout the roadmap.

---

# Skills Gained

After completing this chapter, you can:

* Explain the role of the Python MCP SDK.
* Create a basic MCP server using the official SDK.
* Register Tools, Resources, and Prompts.
* Understand the server lifecycle.
* Apply a production-ready layered architecture while using the SDK.

---

# Chapter Summary

The Python MCP SDK is the implementation layer that turns the MCP specification into working Python applications. It abstracts protocol details such as capability registration, message handling, and transports, allowing developers to focus on building useful capabilities. By combining the SDK with a clean layered architecture, you create MCP servers that are maintainable, testable, and reusable across enterprise AI infrastructure.

---

# AI Infrastructure Architect Note

Think of the relationship this way:

```text
MCP Specification
        │
        ▼
Python MCP SDK
        │
        ▼
Your Architecture
        │
        ▼
Business Logic
        │
        ▼
Infrastructure
```

The **MCP specification** tells you **what** must happen.

The **Python MCP SDK** helps you implement **how** it happens.

Your **architecture** determines **how well** the system will scale over years of development.

From the next chapter onward, you'll begin implementing increasingly realistic MCP capabilities, gradually transforming this simple server into the foundation for your future **Linux, Docker, Git, and Database MCP Servers**.
