# Repository #9 — Simple MCP Server

# Part I — MCP Foundations

# Chapter 4 — Client ↔ Server Communication

---

# Learning Objectives

By the end of this chapter, you will understand:

* How an MCP Client communicates with an MCP Server
* The complete communication lifecycle
* Different MCP transport mechanisms
* Request and response flow
* Session management
* State management
* Communication patterns
* Enterprise communication architecture
* Best practices for production systems

---

# AI Infrastructure Architect Mindset

A beginner thinks:

> "The AI calls a function."

An AI Infrastructure Architect thinks:

> "The AI Client and MCP Server are two independent applications communicating through a standardized protocol."

This distinction is critical.

The client and server may:

* Run on the same machine
* Run in different Docker containers
* Run on different servers
* Run in different cloud regions

They communicate using MCP—not by directly calling each other's Python functions.

---

# Two Independent Systems

The first concept to understand is separation.

```text
+----------------------+
| AI Client            |
|                      |
| Claude Desktop       |
| Cursor              |
| VS Code            |
+----------+-----------+
           │
           │ MCP
           │
+----------v-----------+
| MCP Server           |
|                      |
| Python Application   |
+----------+-----------+
           │
           ▼
   Docker / Git / Linux
```

The AI Client **does not** import Python code from the server.

The MCP Server **does not** know which AI client is using it.

This loose coupling is a core design principle.

---

# Communication Overview

Every interaction follows a predictable flow.

```text
User

↓

AI Client

↓

MCP Request

↓

MCP Server

↓

Execute Tool

↓

MCP Response

↓

AI Client

↓

User
```

Notice that the AI never talks directly to Docker, Git, or Linux.

Everything goes through the MCP Server.

---

# Communication Lifecycle

Let's examine the lifecycle step by step.

```text
Connect
      │
      ▼
Initialize
      │
      ▼
Capability Discovery
      │
      ▼
Invoke Tool
      │
      ▼
Receive Result
      │
      ▼
Repeat
      │
      ▼
Disconnect
```

This same lifecycle occurs whether the client is Claude Desktop or your own AI application.

---

# Step 1 — Connection

Before anything happens, the client connects to the server.

Conceptually:

```text
AI Client
     │
     │ Open Connection
     ▼
MCP Server
```

No tools can be called before a connection exists.

---

# Step 2 — Initialization

The client introduces itself.

The server responds.

```text
Client

↓

Initialize

↓

Server

↓

Capabilities
```

The server may advertise:

* protocol version
* server name
* supported features
* available capabilities

Think of this like two computers saying:

> "Hello, here's what I support."

---

# Step 3 — Discovery

Now the client asks:

```text
"What can you do?"
```

Server responds:

```text
Available Tools

restart_container()

list_images()

system_info()

git_status()
```

The client doesn't need prior knowledge.

This is why one AI client can work with many different MCP servers.

---

# Step 4 — Tool Request

Suppose the user says:

> Restart Redis.

The client chooses the appropriate tool.

```text
AI Client

↓

restart_container

↓

MCP Server
```

The request includes parameters.

Example:

```json
{
  "tool": "restart_container",
  "arguments": {
    "container": "redis"
  }
}
```

The server validates the request before execution.

---

# Step 5 — Tool Execution

The server performs the work.

```text
MCP Server

↓

Docker SDK

↓

Docker Engine

↓

Restart Container

↓

Return Status
```

The client never sees the implementation details.

---

# Step 6 — Response

The server returns structured data.

```json
{
  "status": "success",
  "container": "redis"
}
```

The AI converts this into natural language.

Example:

> Redis container restarted successfully.

---

# Complete Communication Flow

```text
+--------+
| User   |
+---+----+
    |
    ▼
+--------+
| Client |
+---+----+
    |
    | MCP Request
    ▼
+--------+
| Server |
+---+----+
    |
    ▼
Business Logic
    |
    ▼
Infrastructure
    |
    ▲
Business Result
    |
+---+----+
| Server |
+---+----+
    |
    | MCP Response
    ▼
+--------+
| Client |
+---+----+
    |
    ▼
+--------+
| User   |
+--------+
```

---

# Transport Layer

One important concept is **transport**.

The protocol defines communication.

The transport moves the messages.

Think about sending a letter.

Protocol:

> English language.

Transport:

> Postal service.

The same English message can travel by:

* Air mail
* Courier
* Hand delivery

Similarly:

The same MCP message can travel through different transports.

---

# Common MCP Transports

Modern MCP implementations commonly support transports such as:

```text
+----------------------+
| stdio                |
+----------------------+
| Streamable HTTP      |
+----------------------+
```

### stdio

Communication occurs through standard input and standard output.

```text
AI Client

↓

stdin/stdout

↓

MCP Server
```

Ideal for:

* Local development
* Desktop AI applications
* Local tools

Example:

Claude Desktop launching a local Python MCP server.

---

### Streamable HTTP

Communication occurs over HTTP while supporting streaming interactions where appropriate.

```text
AI Client

↓

HTTP

↓

Remote MCP Server
```

Ideal for:

* Cloud deployments
* Enterprise platforms
* Shared MCP services
* Multi-user environments

This allows AI clients to communicate with remote MCP servers in a standardized way.

> **Note:** Older MCP examples may reference additional transports such as SSE. The current specification has evolved, and modern implementations increasingly emphasize Streamable HTTP alongside stdio.

---

# Local Communication

Example:

```text
Laptop

+---------------------------+

Claude Desktop

↓

stdio

↓

Python MCP Server

↓

Filesystem

+---------------------------+
```

Everything runs on one computer.

---

# Enterprise Communication

```text
Employee

↓

AI Client

↓

HTTPS

↓

Load Balancer

↓

Linux MCP Cluster

↓

Linux Servers
```

The AI client doesn't know whether it's talking to:

* one server
* ten servers
* a Kubernetes cluster

The protocol remains the same.

---

# Session Management

Communication usually happens within a session.

```text
Session

├── Initialize
├── Discover
├── Call Tool
├── Call Tool
├── Read Resource
├── Call Tool
└── Disconnect
```

The session maintains context for the duration of the interaction.

---

# Stateful vs Stateless

Some interactions are naturally stateless, while others benefit from session state.

### Stateless

Each request is independent.

```text
Request

↓

Response

Done
```

Good for:

* Reading files
* Listing Docker images
* Querying databases

---

### Stateful

The server remembers information during the session.

```text
Request

↓

Store Context

↓

Next Request

↓

Use Previous Context
```

Useful for:

* Multi-step workflows
* Interactive assistants
* Long-running operations

Choose the simplest model that satisfies your use case.

---

# Error Communication

Not every request succeeds.

Example:

```text
Client

↓

Restart nginx

↓

Server

↓

Container Missing

↓

Structured Error

↓

Client

↓

Explain Error
```

The client should never receive random Python exceptions. It should receive predictable protocol errors that the AI can understand and explain.

---

# Communication Principles

A well-designed MCP interaction follows these principles:

```text
Client

↓

Discover

↓

Validate

↓

Execute

↓

Respond
```

Each step has a clear responsibility.

---

# Enterprise Architecture

```text
                    AI Clients

          Claude     Cursor     IDE

               │        │        │

────────────────┼────────┼────────────

          MCP Gateway / Router

       ┌────────┼───────────┐
       ▼        ▼           ▼

 Linux MCP   Git MCP   Docker MCP

       ▼        ▼           ▼

 Linux      Git Repo    Docker Engine
```

As your platform grows, clients can interact with many specialized MCP servers through a gateway or router.

---

# Integration with Previous Repositories

This chapter builds upon several repositories you've already completed:

| Previous Repository             | Contribution                              |
| ------------------------------- | ----------------------------------------- |
| **Async Python Lab**            | Managing concurrent client requests       |
| **FastAPI Enterprise Template** | Request/response lifecycle concepts       |
| **Docker Production Template**  | Deploying MCP servers in containers       |
| **Redis Streams Lab**           | Event-driven actions after tool execution |
| **AI Tool Calling**             | Tool selection and validation concepts    |

In future repositories, you'll implement these communication patterns in real MCP servers.

---

# Common Beginner Mistakes

### ❌ Mistake 1

Assuming the AI directly imports server code.

**Reality:** The client and server communicate through the MCP protocol.

---

### ❌ Mistake 2

Confusing protocol with transport.

* MCP defines *how* communication works.
* The transport defines *how messages travel* (e.g., stdio or HTTP).

---

### ❌ Mistake 3

Skipping capability discovery.

Clients should discover available capabilities rather than assuming they exist.

---

### ❌ Mistake 4

Returning raw exceptions.

Servers should translate internal failures into structured protocol errors.

---

### ❌ Mistake 5

Building one giant server for every capability.

Prefer multiple focused MCP servers for better scalability, security, and maintainability.

---

# Practical Exercise

Design the communication flow for a local AI coding assistant that needs to:

* Read project files
* Run Git status
* Execute safe Linux commands
* Restart a Docker container

Draw:

1. AI Client
2. Transport (stdio or HTTP)
3. MCP Server(s)
4. Infrastructure components
5. Complete request/response lifecycle

---

# Skills Gained

After completing this chapter, you can:

* Explain how MCP clients and servers communicate.
* Distinguish between protocol and transport.
* Describe the lifecycle of an MCP session.
* Understand local versus remote MCP deployments.
* Design scalable communication architectures using multiple MCP servers.

---

# Chapter Summary

MCP communication is built on a clear separation between AI clients and MCP servers. Clients establish a connection, initialize the session, discover capabilities, invoke tools, receive structured results, and eventually disconnect. The protocol standardizes the interaction, while transports such as **stdio** and **Streamable HTTP** carry the messages. This design enables interoperability, scalability, and clean separation of concerns across local and enterprise deployments.

---

# AI Infrastructure Architect Note

At this point, you should see the progression clearly:

```text
Python Functions
        │
        ▼
REST APIs
        │
        ▼
AI Tool Calling
        │
        ▼
MCP Protocol
        │
        ▼
Client ↔ Server Communication
        │
        ▼
Production MCP Servers
```

Understanding this communication model is essential because **every MCP server you build in the rest of this roadmap—Linux, Docker, Git, Database, and beyond—will rely on the same lifecycle and communication principles**. In the next chapter, we'll explore the three fundamental capability types that MCP exposes: **Tools, Resources, and Prompts**, and how they differ in purpose and usage.
