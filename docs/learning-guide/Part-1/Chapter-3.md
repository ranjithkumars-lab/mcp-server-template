# Repository #9 — Simple MCP Server

# Part I — MCP Foundations

# Chapter 3 — MCP Protocol

---

# Learning Objectives

By the end of this chapter, you will understand:

* What the **Model Context Protocol (MCP)** actually defines
* How an MCP client communicates with an MCP server
* The lifecycle of an MCP session
* The request-response model used in MCP
* How capability discovery works
* The role of JSON-RPC in MCP
* Why protocol standardization enables interoperability
* How protocol design differs from business logic

---

# AI Infrastructure Architect Mindset

A beginner often thinks:

> "MCP is a Python package."

An AI Infrastructure Architect thinks:

> **MCP is a communication protocol.**

Just as:

* HTTP defines web communication
* SMTP defines email communication
* SSH defines remote terminal communication

**MCP defines communication between AI clients and capability providers.**

The protocol doesn't define *what* your tools do—it defines *how* clients and servers communicate.

---

# What Is a Protocol?

A protocol is a **set of agreed rules** for communication.

For example:

### Humans

```text
Person A:

Hello!

↓

Person B:

Hello!
```

Both understand the language.

---

### Computers

```text
Browser

↓

HTTP

↓

Web Server
```

The browser and server both understand HTTP.

---

### AI Systems

```text
AI Client

↓

MCP

↓

MCP Server
```

The client and server both understand MCP.

---

# MCP Is Not Business Logic

Many newcomers misunderstand this.

Suppose you build:

```text
restart_container()
```

MCP **does not** define:

* how Docker works
* how containers restart
* how Python executes code

Instead it defines:

```text
Client

↓

Tool Request

↓

Server

↓

Tool Result
```

The implementation is your responsibility.

The communication is standardized by MCP.

---

# MCP Communication Stack

An enterprise MCP stack looks like this:

```text
+--------------------------------------+
| User                                 |
+--------------------------------------+
                │
                ▼
+--------------------------------------+
| AI Client                            |
+--------------------------------------+
                │
         MCP Protocol
                │
                ▼
+--------------------------------------+
| MCP Server                           |
+--------------------------------------+
                │
                ▼
+--------------------------------------+
| Python / Docker / Git / Linux APIs   |
+--------------------------------------+
```

Notice that MCP sits **between** the AI client and your implementation.

---

# The Foundation: JSON-RPC

The current MCP specification uses **JSON-RPC 2.0** as its messaging format.

This is an important distinction.

The stack looks like:

```text
AI Client
     │
     ▼
Model Context Protocol
     │
     ▼
JSON-RPC Messages
     │
     ▼
Transport
```

MCP defines:

* available methods
* capability negotiation
* lifecycle
* semantics

JSON-RPC defines:

* request format
* response format
* error format
* message identifiers

This layered approach lets MCP focus on AI-specific behavior while relying on a mature RPC standard for message exchange.

---

# What Is JSON-RPC?

JSON-RPC is a lightweight remote procedure call protocol using JSON.

Example:

Client says:

```json
{
  "jsonrpc": "2.0",
  "id": 1,
  "method": "tools/list"
}
```

Server replies:

```json
{
  "jsonrpc": "2.0",
  "id": 1,
  "result": {
    "tools": [
      {
        "name": "restart_container"
      }
    ]
  }
}
```

The client doesn't need to know how the tool is implemented—only how to ask for it.

---

# High-Level MCP Session

A typical interaction follows this sequence:

```text
User
 │
 ▼
AI Client
 │
 ▼
Connect
 │
 ▼
Initialize Session
 │
 ▼
Discover Capabilities
 │
 ▼
Invoke Tools / Read Resources / Use Prompts
 │
 ▼
Receive Results
 │
 ▼
Close Session
```

This lifecycle keeps communication structured and predictable.

---

# Protocol Lifecycle

Let's break the lifecycle into stages.

## Step 1 — Connection

The AI client establishes communication with an MCP server.

```text
AI Client
     │
     │ Connect
     ▼
MCP Server
```

The underlying transport may vary (we'll cover transports in later chapters), but the protocol behavior remains the same.

---

## Step 2 — Initialization

Both sides exchange information about supported capabilities.

```text
Client

↓

Initialize

↓

Server

↓

Initialization Response
```

Typical information includes:

* protocol version
* supported features
* server metadata
* capability declarations

This allows both sides to understand what the other can do.

---

## Step 3 — Capability Discovery

The client asks:

```text
What capabilities do you provide?
```

The server responds with available:

* tools
* resources
* prompts

For example:

```text
Docker MCP Server

Tools:
    restart_container
    stop_container
    list_images

Resources:
    daemon_info

Prompts:
    explain_container_health
```

The client can now make informed decisions.

---

# Dynamic Discovery

One of MCP's biggest advantages is that clients **discover** capabilities instead of hardcoding them.

Without discovery:

```text
AI Client

if Docker:

call API A

if Git:

call API B

if Linux:

call API C
```

With MCP:

```text
AI Client

↓

Ask Server

↓

Receive Available Capabilities

↓

Use Them
```

This makes clients more generic and reusable.

---

# Step 4 — Tool Invocation

Suppose the user asks:

> Restart nginx.

The client already knows a suitable tool exists.

Flow:

```text
User

↓

AI

↓

restart_container()

↓

MCP Server

↓

Docker Engine

↓

Success

↓

AI

↓

User
```

The protocol carries the request and the response. The server performs the work.

---

# Step 5 — Receiving Results

The server returns structured data.

Example:

```json
{
  "status": "success",
  "container": "nginx",
  "message": "Container restarted successfully."
}
```

The AI model can then explain the outcome in natural language.

---

# Error Handling

Protocols must also define failure behavior.

Example:

```text
Tool Request

↓

Container Not Found

↓

Structured Error

↓

AI Explains Failure
```

Instead of crashing or returning random text, the server responds with a predictable error structure.

This consistency is essential for production systems.

---

# Protocol Flow Diagram

```text
+---------+                 +-------------+
| AI      |                 | MCP Server  |
| Client  |                 |             |
+----+----+                 +------+------+
     |                             |
     | Connect                     |
     |---------------------------->|
     |                             |
     | Initialize                  |
     |---------------------------->|
     |<----------------------------|
     | Initialization Response     |
     |                             |
     | List Tools                  |
     |---------------------------->|
     |<----------------------------|
     | Available Tools             |
     |                             |
     | Call Tool                   |
     |---------------------------->|
     |                             |
     | Execute Business Logic      |
     |                             |
     |<----------------------------|
     | Tool Result                 |
```

This sequence is repeated as needed during the session.

---

# Why Protocols Matter

Imagine if every server invented its own communication format.

```text
Docker Server

Custom JSON

Git Server

XML

Linux Server

YAML

Database Server

CSV
```

Every AI client would need custom parsers and logic.

With MCP:

```text
AI Client

↓

One Protocol

↓

Many Servers
```

This dramatically reduces integration complexity.

---

# Comparison with HTTP

| HTTP                           | MCP                                         |
| ------------------------------ | ------------------------------------------- |
| Standard for web communication | Standard for AI capability communication    |
| Browser ↔ Web Server           | AI Client ↔ MCP Server                      |
| Resources identified by URLs   | Capabilities identified by protocol methods |
| Request / Response             | Request / Response                          |
| Widely interoperable           | Designed for interoperable AI systems       |

Both are protocols, but they solve different problems.

---

# Integration with Previous Repositories

This chapter connects with your earlier work:

| Repository                  | Relevance                                             |
| --------------------------- | ----------------------------------------------------- |
| FastAPI Enterprise Template | Understanding request/response communication          |
| Async Python Lab            | Handling concurrent protocol requests                 |
| AI Tool Calling             | Concepts of tool execution now standardized by MCP    |
| Docker Production Template  | Packaging MCP servers                                 |
| Redis Streams Lab           | Asynchronous workflows triggered after tool execution |

---

# Common Beginner Mistakes

### ❌ Mistake 1

Thinking MCP is just JSON.

MCP uses JSON-RPC messages, but the protocol defines much more than data format.

---

### ❌ Mistake 2

Hardcoding available tools in the client.

Clients should discover capabilities dynamically whenever possible.

---

### ❌ Mistake 3

Putting business logic into the protocol layer.

The protocol handles communication; your server implements the business logic.

---

### ❌ Mistake 4

Ignoring structured errors.

Reliable AI systems depend on predictable error responses.

---

# Practical Exercise

Design the protocol flow for an MCP server that manages Linux systems.

The server should expose:

* `system_info`
* `disk_usage`
* `run_command`

Draw the complete interaction from:

1. Client connection
2. Initialization
3. Capability discovery
4. Tool invocation
5. Result delivery
6. Error handling

---

# Skills Gained

After completing this chapter, you can:

* Explain what the MCP protocol standardizes.
* Understand the role of JSON-RPC in MCP.
* Describe the lifecycle of an MCP session.
* Explain capability discovery and dynamic tool usage.
* Distinguish between protocol responsibilities and business logic.

---

# Chapter Summary

The Model Context Protocol defines the communication rules that allow AI clients and MCP servers to interact consistently. Built on top of JSON-RPC 2.0, MCP standardizes initialization, capability discovery, tool invocation, resource access, prompt retrieval, and structured error handling. By separating communication from implementation, MCP enables interoperable AI systems where clients can dynamically discover and use capabilities without custom integrations.

---

# AI Infrastructure Architect Note

Think of the technology stack like this:

```text
+----------------------------------+
| AI Reasoning (LLM)               |
+----------------------------------+
| Model Context Protocol (MCP)     |
+----------------------------------+
| JSON-RPC 2.0                     |
+----------------------------------+
| Transport (stdio / HTTP / etc.)  |
+----------------------------------+
| Operating System / Network        |
+----------------------------------+
```

As an AI Infrastructure Architect, your job is not just to build tools—it is to design **communication contracts** that allow many AI clients and many capability providers to work together seamlessly. In the next chapter, we'll examine **Client ↔ Server Communication** in more detail, including transports, sessions, and how MCP messages travel between processes.
