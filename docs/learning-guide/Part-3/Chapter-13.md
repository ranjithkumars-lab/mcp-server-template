# Repository #9 — Simple MCP Server

# Part III — Production Engineering

# Chapter 13 — Error Handling

---

# Learning Objectives

By the end of this chapter, you will understand:

* Why error handling is critical in MCP servers
* Different categories of errors
* Error propagation through the MCP architecture
* Structured error responses
* Exception handling strategies
* Retry vs fail-fast decisions
* Error logging and recovery
* Production-grade error handling patterns
* Security considerations when reporting errors

---

# AI Infrastructure Architect Mindset

A beginner writes code that works when everything goes right.

An AI Infrastructure Architect designs systems that continue to behave predictably when things go wrong.

The goal is **not to eliminate errors**.

The goal is to **handle errors safely, consistently, and transparently**.

---

# Why Error Handling Matters

Imagine a user asks:

> Restart the Redis container.

Possible outcomes:

```text id="mcp13-001"
Container Exists

↓

Restart Successful

↓

Return Success
```

But what if:

```text id="mcp13-002"
Container Missing

↓

Docker Not Running

↓

Permission Denied

↓

Timeout

↓

Network Failure
```

Production systems must anticipate these failures.

---

# Error Handling Architecture

```text id="mcp13-003"
AI Client

↓

Tool

↓

Service

↓

Adapter

↓

Infrastructure
```

Errors can occur at every layer.

---

# Error Sources

```text id="mcp13-004"
User Input

↓

Validation

↓

Business Logic

↓

External Services

↓

Operating System

↓

Network

↓

Hardware
```

A robust MCP server recognizes that not all failures originate from the same place.

---

# Error Categories

A useful classification:

```text id="mcp13-005"
Errors

├── Validation
├── Business
├── Infrastructure
├── Network
├── Security
└── Internal
```

---

## Validation Errors

User provides invalid input.

Example:

```text id="mcp13-006"
restart_container()

↓

Container Name Missing
```

Return:

> Invalid input.

No infrastructure call should occur.

---

## Business Errors

The request is valid.

The business rules reject it.

Example:

```text id="mcp13-007"
Delete Default Branch

↓

Operation Not Allowed
```

The system is working correctly.

The operation simply violates policy.

---

## Infrastructure Errors

External systems fail.

Example:

```text id="mcp13-008"
Docker Engine Offline

↓

Cannot Restart Container
```

These are common in production.

---

## Network Errors

Example:

```text id="mcp13-009"
Database Server

↓

Network Timeout
```

The MCP server cannot complete the request because communication failed.

---

## Security Errors

Example:

```text id="mcp13-010"
Unauthorized Tool

↓

Permission Denied
```

Never expose privileged operations to unauthorized users.

---

## Internal Errors

Unexpected bugs.

Example:

```text id="mcp13-011"
Python Exception

↓

Unhandled Error
```

These indicate defects that should be investigated and fixed.

---

# Error Propagation

Errors should move upward through the layers.

```text id="mcp13-012"
Infrastructure

↓

Adapter

↓

Service

↓

Tool

↓

MCP Response

↓

AI Client
```

Each layer adds context rather than hiding the error.

---

# Bad Error Handling

```python id="2shj6j"
except Exception:
    pass
```

The error disappears.

No logs.

No diagnostics.

Impossible to troubleshoot.

---

Another bad example:

```python id="rvltfj"
except Exception:
    return "Error"
```

No useful information is provided.

---

# Good Error Handling

```python id="mlabvf"
try:
    ...
except ContainerNotFoundError as exc:
    logger.warning("Container not found")
    raise
```

The error is:

* logged
* categorized
* propagated

---

# Structured Error Responses

Clients should receive predictable responses.

Example:

```json id="o0bhn6"
{
  "error": {
    "code": "CONTAINER_NOT_FOUND",
    "message": "Container 'redis' does not exist."
  }
}
```

Better than:

```text id="mcp13-013"
Something went wrong.
```

Structured errors help AI clients respond intelligently.

---

# Error Lifecycle

```text id="mcp13-014"
Request

↓

Validate

↓

Execute

↓

Failure

↓

Log

↓

Create Structured Error

↓

Return Response
```

Every failure follows the same pattern.

---

# Retry or Fail?

Not every error should be retried.

---

### Retry

Good candidates:

```text id="mcp13-015"
Temporary Network Failure

↓

Timeout

↓

Transient API Error
```

These may succeed on a second attempt.

---

### Fail Fast

Never retry:

```text id="mcp13-016"
Invalid Input

↓

Permission Denied

↓

Missing Parameter
```

Retrying won't solve the problem.

---

# Retry Architecture

```text id="mcp13-017"
Request

↓

Failure

↓

Retry?

↓

Yes

↓

Retry

↓

Success

↓

Return
```

Retry policies should be configurable and bounded.

---

# Layer Responsibilities

## Tool Layer

Responsibilities:

* Validate inputs
* Handle protocol-level errors
* Return structured responses

---

## Service Layer

Responsibilities:

* Business rule validation
* Workflow recovery
* Retry decisions (when appropriate)

---

## Adapter Layer

Responsibilities:

* Catch SDK/API exceptions
* Translate infrastructure errors into domain-specific exceptions

---

# Exception Translation

Never expose raw SDK exceptions directly.

Bad:

```text id="mcp13-018"
DockerException

↓

AI Client
```

Better:

```text id="mcp13-019"
DockerException

↓

ContainerUnavailableError

↓

Structured MCP Error
```

This keeps the protocol stable even if the underlying SDK changes.

---

# Logging Errors

Every meaningful error should be logged.

```text id="mcp13-020"
Request ID

Tool

User

Duration

Error Code

Message
```

Avoid logging the same error repeatedly at multiple layers unless each layer adds meaningful context.

---

# Security Considerations

Never expose:

```text id="mcp13-021"
Python Stack Trace

Database Password

Filesystem Paths

Internal Tokens
```

Instead:

```text id="mcp13-022"
Operation Failed

Reason

Container Not Found
```

Provide enough information for the client without revealing sensitive implementation details.

---

# Error Recovery

Some failures allow recovery.

Example:

```text id="mcp13-023"
Read Cache

↓

Cache Missing

↓

Read Database

↓

Return Data
```

Graceful fallback improves resilience.

---

# Circuit Breakers

Suppose Docker is unavailable.

Without protection:

```text id="mcp13-024"
1000 Requests

↓

1000 Failures
```

With a circuit breaker:

```text id="mcp13-025"
Failure Threshold

↓

Circuit Opens

↓

Reject Requests Quickly

↓

Recover Later
```

This prevents cascading failures in distributed systems.

---

# Enterprise Error Flow

```text id="mcp13-026"
Client

↓

Tool

↓

Service

↓

Adapter

↓

Infrastructure

↓

Exception

↓

Translate

↓

Log

↓

Structured Response

↓

Client
```

This pattern should be consistent across every MCP server.

---

# Integration with Previous Repositories

| Repository                  | Contribution                          |
| --------------------------- | ------------------------------------- |
| Python Production Template  | Exception handling patterns           |
| FastAPI Enterprise Template | HTTP error handling and validation    |
| Docker Production Template  | Docker SDK exception management       |
| Redis Streams Lab           | Handling failures in event processing |
| AI Tool Calling             | Structured tool execution errors      |

These concepts now become standardized within MCP servers.

---

# Common Beginner Mistakes

### ❌ Mistake 1

Swallowing exceptions with empty `except` blocks.

**Better:** Log, categorize, and propagate errors appropriately.

---

### ❌ Mistake 2

Returning vague messages like "Something went wrong."

**Better:** Use structured error codes and clear messages.

---

### ❌ Mistake 3

Retrying every failure.

**Better:** Retry only transient errors; fail fast for validation and authorization issues.

---

### ❌ Mistake 4

Exposing stack traces or sensitive details to clients.

**Better:** Log detailed diagnostics internally and return sanitized error responses.

---

### ❌ Mistake 5

Treating all exceptions the same.

**Better:** Classify errors and handle each category appropriately.

---

# Practical Exercise

Design the error handling strategy for a **Linux MCP Server**.

Consider these scenarios:

* Invalid command arguments
* Command timeout
* Permission denied
* Host unreachable
* Disk full
* Internal Python exception

For each scenario, specify:

* Error category
* Log level
* Retry or fail fast
* Structured error code
* User-facing message

Draw the complete error propagation flow from the operating system back to the AI client.

---

# Skills Gained

After completing this chapter, you can:

* Classify different types of errors in MCP servers.
* Design structured error responses.
* Implement layered exception handling.
* Decide when to retry versus fail fast.
* Translate infrastructure exceptions into stable domain errors.
* Build resilient, production-ready MCP services.

---

# Chapter Summary

Error handling is a core aspect of production engineering. A well-designed MCP server classifies failures, validates inputs early, translates infrastructure exceptions into domain-specific errors, logs meaningful diagnostics, and returns structured responses to AI clients. By combining consistent error handling with appropriate retry policies and recovery mechanisms, you create systems that remain predictable and maintainable even when failures occur.

---

# AI Infrastructure Architect Note

As your roadmap advances toward **Linux MCP**, **Docker MCP**, **Git MCP**, **Database MCP**, and eventually an **Enterprise AI Platform**, failures become inevitable—not exceptional.

A mature AI infrastructure follows this lifecycle:

```text id="mcp13-027"
Request
    │
    ▼
Validate
    │
    ▼
Execute
    │
    ▼
Failure?
    │
 ┌──┴───┐
 │      │
No     Yes
 │      │
 ▼      ▼
Return  Log
Success  │
         ▼
   Translate Error
         │
         ▼
 Structured Response
         │
         ▼
     AI Client
```

The difference between a prototype and a production-grade AI platform is often not how it behaves when everything works—but how gracefully, securely, and consistently it behaves when something goes wrong. The next chapter builds on this foundation by introducing **Testing**, ensuring that these behaviors are verified automatically before your MCP servers ever reach production.
