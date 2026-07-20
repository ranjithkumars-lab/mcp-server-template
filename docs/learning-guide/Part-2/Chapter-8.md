# Repository #9 — Simple MCP Server

# Part II — Building an MCP Server

# Chapter 8 — Creating Resources

---

# Learning Objectives

By the end of this chapter, you will understand:

* What MCP Resources are
* When to use Resources instead of Tools
* Different types of Resources
* How to create Resources using the Python MCP SDK
* Static vs Dynamic Resources
* Resource URIs
* Best practices for designing Resources
* Production architecture for Resource providers
* How Resources integrate with Tools and Prompts

---

# AI Infrastructure Architect Mindset

One of the biggest mistakes beginners make is exposing **everything** as a Tool.

An AI Infrastructure Architect first asks:

> **"Does this request modify the system or simply provide information?"**

If it only provides information, it should usually be a **Resource**, not a Tool.

Think of it this way:

```text
Tool

↓

Changes the world
```

```text
Resource

↓

Describes the world
```

Resources are the AI's "eyes."

They allow the AI to observe the environment before making decisions.

---

# Where Resources Fit

```text
                 MCP Server

      ┌──────────┼──────────┐

      ▼          ▼          ▼

   Tools     Resources    Prompts

      │          │          │

      ▼          ▼          ▼

    Action      Read      Reason
```

Resources allow AI models to understand the current state of the system.

---

# What is a Resource?

A Resource is a **read-only capability** exposed by an MCP Server.

It allows AI clients to retrieve structured information without changing anything.

Examples:

* Configuration files
* Application logs
* System information
* Metrics
* Database schemas
* Git repository metadata

Resources should **never** have side effects.

---

# Tool vs Resource

Suppose the user asks:

> Show me the current Docker containers.

Should this be a Tool?

No.

Nothing is changing.

This is a Resource.

---

Suppose the user asks:

> Restart the Redis container.

Now something changes.

This is a Tool.

---

Comparison:

| Request          | Resource | Tool |
| ---------------- | -------- | ---- |
| Read README.md   | ✅        | ❌    |
| View Docker logs | ✅        | ❌    |
| Get CPU usage    | ✅        | ❌    |
| Restart Docker   | ❌        | ✅    |
| Delete file      | ❌        | ✅    |
| Create database  | ❌        | ✅    |

---

# Resource Architecture

```text
AI Client

↓

Read Resource

↓

MCP Server

↓

Resource Provider

↓

Service

↓

Adapter

↓

Infrastructure
```

Notice that Resources use the same layered architecture as Tools.

---

# Resource URI

Every Resource has a unique URI.

Examples:

```text
config://version

config://application

system://cpu

system://memory

docker://containers

docker://images

git://status

database://schema
```

The URI identifies the Resource.

Think of it like:

```text
HTTP

↓

https://example.com/users

MCP

↓

system://cpu
```

---

# Static Resources

Static Resources always return the same information.

Example:

```python
from mcp.server.fastmcp import FastMCP

mcp = FastMCP("Simple MCP")


@mcp.resource("config://version")
def version() -> str:
    return "1.0.0"
```

Every request returns:

```text
1.0.0
```

---

# Static Resource Flow

```text
Client

↓

config://version

↓

Server

↓

Return "1.0.0"
```

Very simple.

---

# Dynamic Resources

Dynamic Resources read live information.

Example:

```text
system://memory

↓

Read OS

↓

Return Current Memory Usage
```

Unlike static resources, the result changes over time.

---

Example:

```python
@mcp.resource("system://hostname")
def hostname() -> str:
    import socket
    return socket.gethostname()
```

Each machine returns its own hostname.

---

# Parameterized Resources

Resources can also accept parameters.

Imagine:

```text
log://application/{service}
```

Possible requests:

```text
log://application/nginx

log://application/redis

log://application/postgres
```

The server uses the parameter to determine which data to return.

This avoids creating separate resources for every possible service.

---

# Enterprise Resource Examples

## Linux MCP

```text
system://cpu

system://memory

system://disk

system://network

system://os
```

---

## Docker MCP

```text
docker://containers

docker://images

docker://volumes

docker://logs
```

---

## Git MCP

```text
git://status

git://branches

git://history

git://tags
```

---

## Database MCP

```text
database://tables

database://schema

database://indexes

database://views
```

These resources allow AI clients to inspect systems safely.

---

# Resource Registration

Resources are registered when the server starts.

```text
Create Server

↓

Register Resources

↓

Publish Resource List

↓

Ready
```

Clients can then discover them automatically.

---

# Resource Discovery

Client asks:

```text
Available Resources?
```

Server responds:

```text
config://version

system://cpu

system://memory

docker://containers

git://status
```

The client now knows what information it can retrieve.

---

# Internal Architecture

Never access infrastructure directly from the Resource.

Avoid:

```python
@mcp.resource("docker://containers")
def containers():
    ...
    Docker SDK
```

Instead:

```text
Resource

↓

Service

↓

Adapter

↓

Docker SDK
```

Example:

```python
@mcp.resource("docker://containers")
def containers():
    return docker_service.list_containers()
```

The Resource remains thin.

---

# Resource Flow

```text
Client

↓

Read Resource

↓

Resource

↓

Service

↓

Adapter

↓

Infrastructure

↓

Return Data
```

Exactly the same architectural principles apply as with Tools.

---

# Resource Output

Resources should return structured information whenever possible.

Good example:

```json
{
  "hostname": "server-01",
  "cpu_usage": 42,
  "memory_usage": 61
}
```

Better than:

```text
CPU is around 42%.
Memory looks okay.
```

Structured outputs are easier for AI clients to reason about and combine with other capabilities.

---

# Resources + Prompts + Tools

A powerful workflow combines all three.

Example:

```text
User

↓

Read Resource

↓

System Metrics

↓

Use Prompt

↓

Analyze Health

↓

Need Repair?

↓

Run Tool

↓

Restart Service
```

This is the **Observe → Analyze → Act** pattern introduced in Chapter 5.

---

# Resource Design Principles

A good Resource should:

* Be read-only.
* Have a stable, meaningful URI.
* Return structured data.
* Be easy to discover.
* Avoid hidden side effects.
* Perform efficiently.

Resources should never surprise the client by modifying the environment.

---

# Integration with Previous Repositories

This chapter builds on:

| Repository                 | Contribution                                                            |
| -------------------------- | ----------------------------------------------------------------------- |
| Database Foundation        | Schemas and metadata become Resources                                   |
| Docker Production Template | Container state and logs become Resources                               |
| Linux Automation Toolkit   | System information becomes Resources                                    |
| AI Tool Calling            | Read-only capabilities are now formalized as Resources instead of Tools |

These patterns will be reused in every Infrastructure MCP repository.

---

# Common Beginner Mistakes

### ❌ Mistake 1

Creating a Tool that only reads information.

**Better:** Use a Resource.

---

### ❌ Mistake 2

Returning unstructured text.

**Better:** Return structured data that AI clients can process reliably.

---

### ❌ Mistake 3

Putting infrastructure code inside the Resource function.

**Better:** Delegate to services and adapters.

---

### ❌ Mistake 4

Creating dozens of nearly identical Resources.

**Better:** Use parameterized Resources where appropriate.

---

### ❌ Mistake 5

Giving Resources side effects.

Resources should never modify systems.

---

# Practical Exercise

Design a **Linux MCP Server** exposing the following Resources:

* `system://cpu`
* `system://memory`
* `system://disk`
* `system://network`
* `system://hostname`

For each Resource, specify:

* URI
* Data returned
* Service responsible
* Adapter responsible
* Whether it is static or dynamic

Draw the request flow from AI Client to the operating system.

---

# Skills Gained

After completing this chapter, you can:

* Explain the purpose of MCP Resources.
* Distinguish Resources from Tools.
* Create static and dynamic Resources using the Python MCP SDK.
* Design stable Resource URIs.
* Build layered, production-ready Resource implementations.
* Integrate Resources into broader AI workflows.

---

# Chapter Summary

MCP Resources provide AI clients with **read-only access** to structured information. They are identified by stable URIs, can be static or dynamic, and should always be implemented using a layered architecture that separates protocol handling from business logic and infrastructure access. By exposing system state safely and consistently, Resources enable AI clients to observe the environment before reasoning or taking action.

---

# AI Infrastructure Architect Note

Think of an experienced infrastructure engineer diagnosing a production issue:

```text
          Observe
        (Resources)
             │
             ▼
      Understand State
             │
             ▼
      Make a Decision
             │
             ▼
        Take Action
         (Tools)
```

A well-designed AI system follows the same discipline. **Resources come first**, because intelligent automation starts with accurate observation. As you move into the upcoming **Linux MCP**, **Docker MCP**, **Git MCP**, and **Database MCP** repositories, you'll expose rich operational data as Resources, enabling AI clients to make informed, context-aware decisions before invoking any Tool.
