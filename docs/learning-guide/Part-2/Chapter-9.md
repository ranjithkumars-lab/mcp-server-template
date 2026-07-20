# Repository #9 — Simple MCP Server

# Part II — Building an MCP Server

# Chapter 9 — Creating Tools

---

# Learning Objectives

By the end of this chapter, you will understand:

* What MCP Tools are
* When to create a Tool instead of a Resource
* How to create Tools using the Python MCP SDK
* Tool inputs and outputs
* Tool validation
* Tool execution flow
* Production architecture for Tools
* Security considerations
* Best practices for enterprise Tool design

---

# AI Infrastructure Architect Mindset

If **Resources are the AI's eyes**, then **Tools are the AI's hands**.

Resources help the AI **observe** the world.

Tools allow the AI to **change** the world.

An AI Infrastructure Architect asks one simple question:

> **"Will this operation modify state or perform an action?"**

If the answer is **yes**, it belongs in a **Tool**.

---

# Where Tools Fit

```text
                 MCP Server

      ┌──────────┼──────────┐

      ▼          ▼          ▼

   Tools     Resources    Prompts

      │          │          │

      ▼          ▼          ▼

    Action      Read      Reason
```

Tools are responsible for **executing operations**.

---

# What is a Tool?

A Tool is an executable capability exposed by an MCP Server.

Unlike Resources:

* Tools perform work
* Tools may change state
* Tools may have side effects
* Tools usually require input parameters

Examples:

* Restart Docker container
* Create Git branch
* Execute Linux command
* Create database
* Send email
* Deploy application

---

# Resource vs Tool

| Operation         | Resource | Tool |
| ----------------- | -------- | ---- |
| Read logs         | ✅        | ❌    |
| View CPU usage    | ✅        | ❌    |
| Get Git status    | ✅        | ❌    |
| Restart container | ❌        | ✅    |
| Delete file       | ❌        | ✅    |
| Create branch     | ❌        | ✅    |

Simple rule:

```text
Read

↓

Resource
```

```text
Modify

↓

Tool
```

---

# Tool Architecture

```text
AI Client

↓

Invoke Tool

↓

MCP Server

↓

Tool

↓

Service

↓

Adapter

↓

Infrastructure
```

The Tool itself should remain thin.

---

# Creating a Tool

Using the Python MCP SDK:

```python
from mcp.server.fastmcp import FastMCP

mcp = FastMCP("Simple MCP Server")


@mcp.tool()
def add(a: int, b: int) -> int:
    """Add two numbers."""
    return a + b
```

The decorator registers the function as an MCP Tool.

The AI client discovers it automatically.

---

# A More Realistic Example

Imagine a Linux MCP Server.

```python
@mcp.tool()
def restart_service(service: str) -> str:
    return linux_service.restart(service)
```

Notice what the Tool **doesn't** do:

* execute system commands
* validate business rules
* interact with the operating system

Instead, it delegates to the service layer.

---

# Tool Registration

Server startup:

```text
Create Server

↓

Register Tool

↓

Publish Tool Metadata

↓

Ready
```

Clients can now discover:

```text
restart_service()

disk_cleanup()

run_command()
```

No hardcoded knowledge is required in the client.

---

# Tool Discovery

Client asks:

```text
Available Tools?
```

Server responds:

```text
restart_service

disk_cleanup

system_update

run_command
```

The AI selects the most appropriate Tool based on the user's request.

---

# Tool Inputs

Most Tools require parameters.

Example:

```python
@mcp.tool()
def restart_container(name: str):
    ...
```

Input:

```json
{
  "name": "redis"
}
```

The server validates the input before execution.

---

# Tool Outputs

Good Tool outputs are structured.

Example:

```json
{
  "status": "success",
  "container": "redis",
  "restarted": true
}
```

Avoid returning vague free-form text unless that's the intended output.

Structured results are easier for AI clients to interpret, combine, and reason about.

---

# Tool Execution Flow

```text
User

↓

AI Client

↓

Tool Request

↓

Tool

↓

Service

↓

Adapter

↓

Infrastructure

↓

Result

↓

AI Client

↓

User
```

This layered flow keeps responsibilities clear.

---

# Layer Responsibilities

## Tool

Responsibilities:

* Receive request
* Validate basic inputs
* Call service
* Return result

Should **not**:

* contain business logic
* access Docker directly
* run shell commands directly

---

## Service

Responsibilities:

* Business rules
* Workflow orchestration
* Authorization checks (if applicable)
* Data transformation

Example:

```text
Restart Service

↓

Check Status

↓

Already Running?

↓

Restart

↓

Return Result
```

---

## Adapter

Responsibilities:

* Docker SDK
* subprocess
* Git CLI
* Database driver
* Cloud SDK

The adapter is the only layer that communicates with the external system.

---

# Example Architecture

```text
restart_container()

↓

DockerService

↓

DockerAdapter

↓

Docker SDK

↓

Docker Engine
```

This makes the system easy to test and maintain.

---

# Tool Validation

Before execution:

```text
Input

↓

Validate

↓

Authorized?

↓

Execute

↓

Return
```

Validation should occur before any side effects.

Examples:

* required parameters
* allowed values
* permissions
* safety checks

---

# Safe vs Dangerous Tools

Safe Tool:

```text
get_disk_usage()
```

Dangerous Tool:

```text
rm -rf /
```

Enterprise systems classify Tools by risk level.

Example:

```text
Low Risk

Read Cache
```

```text
Medium Risk

Restart Service
```

```text
High Risk

Delete Database
```

High-risk Tools often require additional safeguards, such as approvals or restricted access.

---

# Error Handling

Bad:

```text
Python Exception

↓

Crash
```

Good:

```text
Infrastructure Error

↓

Structured Error

↓

AI Client

↓

Natural Explanation
```

The Tool should never expose internal implementation details to the client.

---

# Enterprise Example

Docker MCP Server

```text
Tools

restart_container()

stop_container()

build_image()

remove_image()

prune_images()
```

Internally:

```text
Tool

↓

Docker Service

↓

Docker Adapter

↓

Docker SDK

↓

Docker Engine
```

The client only sees the Tool interface.

---

# Tool Metadata

Every Tool should have:

* Name
* Description
* Input schema
* Output schema
* Documentation

Example:

```text
Tool

Name:
restart_container

Description:
Restart an existing Docker container.

Input:
container_name

Output:
restart status
```

Good metadata helps AI clients choose the correct Tool.

---

# Designing Good Tools

Good Tools should:

* Perform one action.
* Have a clear name.
* Accept validated inputs.
* Return structured outputs.
* Be deterministic where possible.
* Be easy to test.

Avoid "god tools" like:

```python
manage_everything()
```

Prefer:

```python
restart_container()

stop_container()

list_images()
```

Each Tool has a single responsibility.

---

# Integration with Previous Repositories

This chapter builds directly on:

| Repository                  | Contribution                                          |
| --------------------------- | ----------------------------------------------------- |
| AI Tool Calling             | Tool registration, validation, and execution concepts |
| Python Production Template  | Modular project organization                          |
| FastAPI Enterprise Template | Request validation and service layers                 |
| Docker Production Template  | Docker operations become MCP Tools                    |
| Linux Automation Toolkit    | Linux automation commands become MCP Tools            |

The main difference is that Tools are now exposed through the MCP protocol instead of a custom application.

---

# Common Beginner Mistakes

### ❌ Mistake 1

Putting all business logic inside Tool functions.

**Better:** Delegate to services.

---

### ❌ Mistake 2

Calling infrastructure directly from Tools.

**Better:** Use adapters.

---

### ❌ Mistake 3

Returning inconsistent output formats.

**Better:** Return predictable, structured results.

---

### ❌ Mistake 4

Creating Tools that perform multiple unrelated actions.

**Better:** Follow the Single Responsibility Principle.

---

### ❌ Mistake 5

Skipping validation.

**Better:** Validate inputs and permissions before executing any operation.

---

# Practical Exercise

Design a **Docker MCP Server** exposing the following Tools:

* `restart_container`
* `stop_container`
* `build_image`
* `remove_image`
* `prune_images`

For each Tool, define:

* Name
* Description
* Input parameters
* Output structure
* Service layer
* Adapter layer
* Risk level (Low / Medium / High)

Draw the complete execution flow from AI Client to Docker Engine.

---

# Skills Gained

After completing this chapter, you can:

* Explain the purpose of MCP Tools.
* Create Tools using the Python MCP SDK.
* Design clean Tool interfaces.
* Separate protocol handling from business logic.
* Build secure, maintainable, production-ready Tool implementations.
* Apply layered architecture to Tool execution.

---

# Chapter Summary

MCP Tools are executable capabilities that allow AI clients to perform actions and modify systems. They should be narrowly focused, accept validated inputs, return structured outputs, and delegate business logic to service layers. By separating Tools from infrastructure through services and adapters, you create reusable, testable, and maintainable MCP servers suitable for enterprise AI platforms.

---

# AI Infrastructure Architect Note

The progression you've learned so far forms a complete capability model:

```text
            Observe
          (Resources)
               │
               ▼
            Analyze
           (Prompts)
               │
               ▼
              Act
            (Tools)
```

This **Observe → Analyze → Act** pattern is the foundation of autonomous AI systems.

As you move into the upcoming **Linux MCP**, **Docker MCP**, **Git MCP**, and **Database MCP** repositories, you'll implement real-world operational Tools that can safely interact with production infrastructure while following the same layered architecture, validation, and security principles established in this repository.
