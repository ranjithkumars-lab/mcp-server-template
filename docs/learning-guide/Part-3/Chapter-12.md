# Repository #9 — Simple MCP Server

# Part III — Production Engineering

# Chapter 12 — Logging

---

# Learning Objectives

By the end of this chapter, you will understand:

* Why logging is essential for MCP servers
* The difference between logs, metrics, and traces
* Structured logging
* Log levels
* Centralized logging architecture
* Logging best practices
* Security considerations
* Production logging strategies
* How logs support observability

---

# AI Infrastructure Architect Mindset

Many beginners use logging like this:

```python
print("Tool started")
print("Container restarted")
print("Done")
```

This works while learning.

It completely fails in production.

An AI Infrastructure Architect understands:

> **Logs are not for developers. Logs are for operating production systems.**

Every log should answer questions like:

* What happened?
* When did it happen?
* Which user requested it?
* Which tool executed?
* Was it successful?
* How long did it take?

---

# Why Logging Matters

Imagine your Docker MCP Server fails.

The user reports:

> "Restart container isn't working."

Without logs:

```text id="mcp12-001"
❌ No information
```

You have no idea:

* which container
* which user
* which server
* what failed
* why it failed

---

With proper logging:

```text id="mcp12-002"
2026-07-20 14:31:22

Tool: restart_container

Container: redis

User: developer01

Status: Failed

Reason: Container not found
```

The problem becomes immediately understandable.

---

# Logging Architecture

```text id="mcp12-003"
User

↓

AI Client

↓

MCP Server

↓

Logger

↓

Console

File

Log Aggregation
```

Every important event should flow through a centralized logger.

---

# Logging vs Metrics vs Traces

These concepts are often confused.

| Component | Purpose                         |
| --------- | ------------------------------- |
| Logs      | Record events                   |
| Metrics   | Measure performance             |
| Traces    | Follow requests across services |

Example:

```text id="mcp12-004"
Request

↓

Log

↓

Metric

↓

Trace
```

All three together form **Observability**.

We'll study observability in detail later.

---

# What Should Be Logged?

A production MCP server typically logs:

```text id="mcp12-005"
Server Started

Configuration Loaded

Tool Executed

Resource Read

Prompt Requested

Validation Failed

Authorization Failed

Infrastructure Error

Server Shutdown
```

Think in terms of significant events, not every line of code.

---

# Logging Flow

```text id="mcp12-006"
Client Request

↓

Validate

↓

Log Start

↓

Execute

↓

Log Result

↓

Return Response
```

Every request has a beginning and an end.

---

# Central Logger

Never do this:

```python
print("Restarting...")
```

Instead:

```python
logger.info("Restarting container", extra={
    "container": container_name
})
```

The logger handles formatting and output consistently.

---

# Repository Structure

```text id="mcp12-007"
app/

logging.py

config.py

server.py

services/

tools/

resources/
```

Only `logging.py` configures logging.

Everything else imports the logger.

---

# Log Levels

Not every event has the same importance.

```text id="mcp12-008"
DEBUG

INFO

WARNING

ERROR

CRITICAL
```

Each level serves a different purpose.

---

## DEBUG

Detailed information for development.

Example:

```text id="mcp12-009"
Starting Docker Adapter

Loading Configuration

Tool Parameters
```

Usually disabled in production.

---

## INFO

Normal application events.

Example:

```text id="mcp12-010"
Server Started

Tool Executed

User Connected

Configuration Loaded
```

Most production logs are INFO.

---

## WARNING

Unexpected but recoverable situations.

Example:

```text id="mcp12-011"
Configuration Missing

Retry Attempt

Slow Response
```

The application continues running.

---

## ERROR

An operation failed.

Example:

```text id="mcp12-012"
Docker Connection Failed

Database Timeout

Tool Execution Failed
```

Errors require investigation.

---

## CRITICAL

The server cannot continue safely.

Example:

```text id="mcp12-013"
Configuration Invalid

Unable to Start Server

Database Unavailable
```

The application may terminate.

---

# Structured Logging

Avoid:

```text id="mcp12-014"
Restarted container.
```

Better:

```json
{
  "timestamp": "2026-07-20T14:31:22Z",
  "level": "INFO",
  "tool": "restart_container",
  "container": "redis",
  "status": "success",
  "duration_ms": 145
}
```

Structured logs are:

* machine-readable
* searchable
* filterable
* suitable for dashboards

---

# Request Lifecycle Logging

```text id="mcp12-015"
Request Received

↓

Validation Passed

↓

Tool Started

↓

Tool Completed

↓

Response Sent
```

Each step can generate an appropriate log entry.

---

# Example Flow

User:

> Restart Redis

Logs:

```text id="mcp12-016"
INFO
Request Received

↓

INFO
Executing restart_container

↓

INFO
Calling Docker Adapter

↓

INFO
Container Restarted

↓

INFO
Response Sent
```

If something fails:

```text id="mcp12-017"
ERROR

Container Not Found
```

The failure is clearly recorded.

---

# Logging Context

Good logs include context.

Example:

```text id="mcp12-018"
Request ID

Session ID

User

Tool

Duration

Server

Environment
```

Without context, logs become difficult to interpret in distributed systems.

---

# Correlation IDs

Enterprise systems assign each request a unique identifier.

```text id="mcp12-019"
Request

↓

Correlation ID

↓

All Logs
```

Example:

```text id="mcp12-020"
Request

ID: abc123

↓

Validation

ID: abc123

↓

Docker Call

ID: abc123

↓

Response

ID: abc123
```

This makes it easy to reconstruct the complete lifecycle of a request.

---

# Logging in Services

Recommended architecture:

```text id="mcp12-021"
Tool

↓

Service

↓

Logger

↓

Adapter

↓

Infrastructure
```

Each layer logs events relevant to its responsibilities.

Avoid duplicate logging of the same event across multiple layers.

---

# Logging Errors

Bad:

```python
except Exception:
    pass
```

Even worse:

```python
except Exception:
    print("Error")
```

Better:

```python
logger.exception("Failed to restart container")
```

This records the failure while preserving diagnostic information.

---

# Security and Logging

Never log:

```text id="mcp12-022"
Passwords

API Keys

JWT Tokens

Private Keys

Database Passwords
```

Instead:

```text id="mcp12-023"
User Authenticated

API Key Used

Secret Loaded
```

Record the event—not the secret itself.

---

# Log Destinations

Production systems usually send logs to multiple destinations.

```text id="mcp12-024"
Application

↓

Logger

↓

Console

↓

File

↓

Central Log Platform
```

Examples of centralized log platforms include:

* ELK Stack (Elasticsearch, Logstash, Kibana)
* Loki + Grafana
* OpenSearch
* Cloud-native logging services

---

# Logging Configuration

Logging should be configurable.

```text id="mcp12-025"
LOG_LEVEL=INFO

LOG_FORMAT=json

LOG_OUTPUT=stdout
```

Avoid hardcoding these values.

---

# Enterprise Logging Architecture

```text id="mcp12-026"
               MCP Server

                    │

              Structured Logger

                    │

      ┌─────────────┼─────────────┐

      ▼             ▼             ▼

   Console       Log File     Log Platform

                                      │

                                      ▼

                                 Dashboards
```

This enables operators to search, monitor, and analyze production behavior.

---

# Integration with Previous Repositories

| Repository                  | Contribution                                   |
| --------------------------- | ---------------------------------------------- |
| Python Production Template  | Logging configuration and project organization |
| FastAPI Enterprise Template | Request lifecycle logging                      |
| Docker Production Template  | Container logs and runtime diagnostics         |
| Redis Streams Lab           | Event logging                                  |
| Event Driven Python         | Correlation IDs across asynchronous workflows  |

Logging becomes even more valuable as systems become distributed.

---

# Common Beginner Mistakes

### ❌ Mistake 1

Using `print()` instead of a logging framework.

**Better:** Use Python's `logging` module or a structured logging library.

---

### ❌ Mistake 2

Logging sensitive information.

**Better:** Log identifiers or events, never secrets.

---

### ❌ Mistake 3

Logging everything at `ERROR`.

**Better:** Use the correct log level.

---

### ❌ Mistake 4

Writing vague log messages.

**Better:** Include meaningful context and structured fields.

---

### ❌ Mistake 5

Scattering logging configuration across the codebase.

**Better:** Centralize configuration in a dedicated logging module.

---

# Practical Exercise

Design the logging strategy for a **Docker MCP Server**.

For the following events, determine:

* Log level
* Fields to include
* Whether to log in the Tool, Service, or Adapter layer

Events:

* Server startup
* Tool invocation
* Docker API timeout
* Invalid user input
* Container restarted successfully
* Unauthorized request
* Server shutdown

Also define:

* Log format (text or JSON)
* Log destinations
* Log retention strategy

---

# Skills Gained

After completing this chapter, you can:

* Design a production logging strategy for MCP servers.
* Use structured logging effectively.
* Choose appropriate log levels.
* Add contextual information to logs.
* Protect sensitive data while logging.
* Prepare logging for enterprise observability platforms.

---

# Chapter Summary

Logging is a fundamental operational capability of every production MCP server. Rather than using simple print statements, production systems rely on centralized, structured logging with appropriate log levels, contextual metadata, and secure handling of sensitive information. Effective logging provides the foundation for troubleshooting, auditing, monitoring, and observability as AI infrastructure grows in complexity.

---

# AI Infrastructure Architect Note

As your AI platform expands, a single user request may flow through multiple components:

```text id="mcp12-027"
AI Client
      │
      ▼
Linux MCP
      │
      ▼
Docker MCP
      │
      ▼
Database MCP
      │
      ▼
AI Gateway
```

Without consistent logging, diagnosing failures across this chain becomes nearly impossible.

With structured logs and correlation IDs, you can trace a request from the AI client through every MCP server and infrastructure component. This operational visibility is one of the defining characteristics of production-grade AI infrastructure and sets the stage for the next chapter, where you'll learn how to handle failures systematically through **Error Handling**.
