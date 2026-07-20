# Repository #9 — Simple MCP Server

# Part I — MCP Foundations

# Chapter 2 — MCP Architecture

---

# Learning Objectives

By the end of this chapter, you will understand:

* The architecture of the **Model Context Protocol (MCP)**
* The responsibilities of each architectural component
* How AI clients and MCP servers communicate
* The difference between the protocol layer and the implementation layer
* How multiple MCP servers work together
* How enterprise AI systems are designed around MCP
* Why MCP architecture is scalable and modular

---

# AI Infrastructure Architect Mindset

Beginners often think of MCP as:

> "A Python library that lets AI call functions."

An AI Infrastructure Architect thinks differently:

> **MCP is an architectural contract that decouples AI reasoning from operational capabilities.**

The AI model is responsible for **thinking**.

The MCP server is responsible for **doing**.

This separation is one of the key principles of modern AI infrastructure.

---

# From Tool Calling to MCP

In the previous repository (**AI Tool Calling**), the architecture looked like this:

```text
             User
               │
               ▼
          AI Application
               │
               ▼
         Tool Registry
               │
       ┌───────┼────────┐
       ▼       ▼        ▼
    Python    REST     Linux
    Tools      APIs     Tools
```

The AI application owned everything:

* Tool discovery
* Validation
* Execution
* Result handling

This worked well—but only inside a single application.

---

# The Limitation

Imagine three AI clients:

```text
Cursor
Claude Desktop
VS Code AI
```

Each needs:

* Docker tools
* Git tools
* Database tools
* Linux tools

Without MCP:

```text
Cursor -------- Docker API
       \------ Git API
       \------ Linux API

Claude ------- Docker API
       \------ Git API
       \------ Linux API

VS Code ------ Docker API
        \----- Git API
        \----- Linux API
```

Every client builds the same integrations independently.

This creates:

* duplicated code
* inconsistent behavior
* duplicated security
* duplicated maintenance

---

# MCP Architecture Solves This

Instead:

```text
             AI Clients

   Cursor   Claude   VS Code
        \      |      /
         \     |     /
          \    |    /
           ▼   ▼   ▼

        Model Context Protocol

                │

        MCP Servers

 ┌────────┬─────────┬─────────┐
 │        │         │         │
Docker   Git      Linux   Database
Server   Server   Server    Server
```

Now:

Every AI client speaks the same protocol.

Every service exposes the same protocol.

---

# The Four Architectural Layers

Enterprise MCP systems can be viewed as four layers.

```text
+--------------------------------+
| Layer 1 : AI Client            |
+--------------------------------+
| Layer 2 : MCP Protocol         |
+--------------------------------+
| Layer 3 : MCP Server           |
+--------------------------------+
| Layer 4 : Infrastructure       |
+--------------------------------+
```

Each layer has a different responsibility.

---

# Layer 1 — AI Client

The AI client is where users interact with AI.

Examples include:

* ChatGPT (with MCP support)
* Claude Desktop
* Cursor
* VS Code extensions
* Open-source AI agents
* Custom enterprise assistants

Responsibilities:

* receive user requests
* communicate with AI models
* discover MCP servers
* invoke tools
* display results

The client **does not** implement infrastructure logic.

---

# Layer 2 — MCP Protocol

This is the communication contract.

It defines:

* how capabilities are discovered
* how tools are invoked
* how resources are read
* how prompts are requested
* request/response formats
* error handling
* protocol semantics

Think of it as:

```text
HTTP

for Websites

↓

MCP

for AI Capabilities
```

The protocol ensures interoperability between clients and servers.

---

# Layer 3 — MCP Server

This is where capabilities are exposed.

An MCP server may provide:

```text
Tools

Resources

Prompts
```

Examples:

Docker MCP Server

```text
restart_container()

stop_container()

list_images()
```

Git MCP Server

```text
git_status()

git_commit()

git_branch()
```

Linux MCP Server

```text
run_command()

disk_usage()

system_info()
```

The server translates protocol requests into real operations.

---

# Layer 4 — Infrastructure

This is where the actual work happens.

Examples:

```text
Docker Engine

Linux

Git

Redis

PostgreSQL

Filesystem

Kubernetes

Cloud APIs
```

The infrastructure is unaware of MCP.

It simply exposes native interfaces:

* CLI
* SDK
* REST API
* Database driver
* System calls

The MCP server acts as the adapter between the protocol and these native interfaces.

---

# Complete Architecture

```text
                   User
                     │
                     ▼
          +-------------------+
          |   AI Client       |
          +-------------------+
                     │
                     │ MCP
                     ▼
          +-------------------+
          |   MCP Server      |
          +-------------------+
           │      │       │
           ▼      ▼       ▼
         Tools Resources Prompts
           │
           ▼
    +-----------------------+
    | Infrastructure Layer  |
    +-----------------------+
      │     │      │     │
      ▼     ▼      ▼     ▼
   Linux Docker Git PostgreSQL
```

Each component has a single responsibility, making the system easier to maintain and extend.

---

# Why the Separation Matters

Suppose tomorrow you replace Docker with Podman.

Without MCP:

Every AI client changes.

With MCP:

Only the Docker MCP Server changes internally.

Clients continue calling the same tool interface.

This decoupling is a major architectural benefit.

---

# Multiple MCP Servers

Enterprise environments rarely use one large MCP server.

Instead:

```text
                 AI Client

                      │

       ┌──────────────┼──────────────┐
       ▼              ▼              ▼

 Docker MCP      Git MCP      Database MCP

       ▼              ▼              ▼

 Docker         Git Repo      PostgreSQL
```

Each server owns a specific domain.

Benefits:

* independent deployment
* isolated permissions
* smaller codebases
* easier scaling
* separate teams
* improved security

This aligns with the microservices principles you've already studied.

---

# Enterprise Architecture Example

Imagine a DevOps AI assistant.

A user asks:

> "Deploy version 2.5 and show me the database status."

The AI client may interact with multiple MCP servers:

```text
User
 │
 ▼
AI Client
 │
 ├──────────────► Docker MCP
 │
 ├──────────────► Git MCP
 │
 ├──────────────► Database MCP
 │
 └──────────────► Linux MCP
```

Each server performs only the tasks it is responsible for, and the AI client combines the results into a single response.

---

# Request Flow

```text
User

↓

AI Client

↓

Discover Available Tools

↓

Choose Tool

↓

Send MCP Request

↓

MCP Server

↓

Execute Tool

↓

Infrastructure

↓

Return Result

↓

AI Client

↓

User
```

Notice that the AI client doesn't need to know *how* the tool works internally—it only needs the protocol.

---

# Comparison: Traditional vs MCP

| Traditional Integration      | MCP Architecture                |
| ---------------------------- | ------------------------------- |
| Direct API integration       | Standard protocol               |
| Custom code for each service | Common interface                |
| Tight coupling               | Loose coupling                  |
| Difficult maintenance        | Centralized capability exposure |
| Repeated implementations     | Reusable servers                |
| Client-specific integrations | Client-independent servers      |

---

# Integration with Previous Repositories

This chapter builds directly on your previous work:

| Repository                  | Contribution                                          |
| --------------------------- | ----------------------------------------------------- |
| Python Production Template  | Organizing server projects                            |
| Async Python Lab            | Concurrent request handling                           |
| FastAPI Enterprise Template | API and service design patterns                       |
| Docker Production Template  | Packaging MCP servers                                 |
| Redis Streams Lab           | Event-driven workflows behind tools                   |
| Event Driven Python         | Asynchronous processing after tool execution          |
| AI Tool Calling             | Tool registration, validation, and execution concepts |

In upcoming repositories, you'll transform these concepts into dedicated MCP servers for Linux, Docker, Git, and databases.

---

# Common Beginner Mistakes

### ❌ Mistake 1

Building one giant MCP server that exposes every possible capability.

**Better approach:** Create focused servers by domain.

---

### ❌ Mistake 2

Putting business logic inside the AI client.

The client should orchestrate requests, not implement infrastructure operations.

---

### ❌ Mistake 3

Assuming MCP replaces existing APIs.

It doesn't. MCP servers wrap existing APIs, SDKs, and CLIs behind a common protocol.

---

### ❌ Mistake 4

Ignoring permissions.

Not every client should have access to every tool. Authentication and authorization become critical in production environments.

---

# Practical Exercise

Design an MCP-based architecture for an AI-powered operations assistant that can:

* Restart Docker containers
* Check Git repository status
* Query PostgreSQL
* Read application logs
* Retrieve system information

Identify:

* AI client
* MCP servers
* Tools
* Resources
* Underlying infrastructure

Sketch the communication flow between these components.

---

# Skills Gained

After this chapter, you can:

* Explain the layered architecture of MCP.
* Describe the responsibilities of AI clients, the protocol, MCP servers, and infrastructure.
* Understand why MCP promotes loose coupling and interoperability.
* Design systems using multiple domain-specific MCP servers.
* Relate MCP architecture to modern microservice and platform engineering principles.

---

# Chapter Summary

MCP architecture separates AI reasoning from operational capabilities by introducing a standardized protocol between AI clients and infrastructure services. The architecture consists of four layers: AI Client, MCP Protocol, MCP Server, and Infrastructure. This layered design enables multiple AI clients to reuse the same capabilities, simplifies maintenance, improves scalability, and provides a solid foundation for enterprise AI systems.

---

# AI Infrastructure Architect Note

The architectural evolution you've followed across the roadmap is intentional:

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
MCP Architecture
        │
        ▼
Infrastructure MCP Servers
        │
        ▼
AI Platform
        │
        ▼
Enterprise AI Infrastructure
```

In the next chapter, we'll go one level deeper into **the MCP Protocol itself**—how clients and servers exchange messages, discover capabilities, invoke tools, and communicate using the standardized protocol that makes this architecture possible.
