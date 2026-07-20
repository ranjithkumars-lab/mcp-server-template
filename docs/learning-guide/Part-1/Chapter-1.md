# Repository #9 — Simple MCP Server

# Part I — MCP Foundations

# Chapter 1 — What is MCP?

---

# Learning Objectives

By the end of this chapter, you will understand:

* Why Model Context Protocol (MCP) was created
* The problem MCP solves
* How MCP differs from traditional API integrations
* The major components of MCP
* How AI applications communicate through MCP
* Why MCP is becoming an important standard for AI infrastructure
* How MCP fits into your AI Infrastructure Architect roadmap

---

# Position in Your Roadmap

```
Foundation
│
├── Git Professional Workflow
├── Python Production Template
├── Async Python Lab
├── FastAPI Enterprise Template
└── Python CI Template
        │
        ▼
Infrastructure
│
├── Linux Automation Toolkit
├── Python SSH Framework
├── Docker Production Template
├── Database Foundation
├── Redis Streams Lab
└── Event Driven Python
        │
        ▼
AI Integration
│
├── Local AI Lab ✔
├── AI Tool Calling ✔
└── Simple MCP Server  ← You are here
```

Everything you've learned so far now comes together.

* Python → Build services
* FastAPI → Create APIs
* Docker → Package services
* Redis Streams → Event communication
* Tool Calling → Allow AI to execute actions

Now we'll learn **how AI discovers and uses those capabilities through a standard protocol.**

---

# AI Infrastructure Architect Mindset

Most beginners think:

> "I need to connect my AI model directly to my database, Docker, Git, Linux..."

Enterprise architects think differently.

They ask:

> **How can every AI model communicate with every tool using one common language?**

That common language is **MCP**.

Instead of teaching every AI model how to use every API individually, MCP provides a standardized interface.

Think of it as **USB-C for AI applications**.

---

# The Problem Before MCP

Imagine you build an AI assistant.

It needs to access:

```
Git
Docker
Linux
PostgreSQL
Redis
Filesystem
Slack
Jira
AWS
Azure
GitHub
```

Without MCP:

```
           AI

        /   |    \
      API API API API API

 Git  Docker Linux SQL AWS
```

Every integration is different.

Different authentication.

Different JSON.

Different documentation.

Different SDK.

Different error handling.

Different maintenance.

This quickly becomes impossible to scale.

---

# Traditional AI Integration

Suppose an AI wants to list Docker containers.

Without MCP:

```
AI

↓

Generate HTTP Request

↓

Docker REST API

↓

Authentication

↓

JSON Parsing

↓

Business Logic

↓

Return Result
```

Now do this again for:

* Git
* Linux
* AWS
* Kubernetes
* PostgreSQL
* Redis
* Jenkins
* Jira

Every integration is unique.

---

# The Scaling Problem

Suppose we have

```
10 AI Models

20 Services
```

Without a standard:

```
10 × 20

=

200 integrations
```

Every new model requires connecting to every tool again.

Maintenance becomes enormous.

---

# MCP Solves This

Instead:

```
          AI Client

              │

      Model Context Protocol

              │

      MCP Server

     ┌─────┬──────┬───────┐
     │     │      │
 Docker Git Linux Database
```

Every AI speaks MCP.

Every service exposes MCP.

No custom integration per model.

---

# What is MCP?

**Model Context Protocol (MCP)** is an open protocol that standardizes how AI applications discover and interact with external capabilities such as tools, resources, and prompts.

Instead of each AI system inventing its own integration method, MCP defines a common way for:

* discovering available capabilities
* invoking tools
* accessing structured resources
* reusing prompts
* exchanging context between AI clients and servers

This separation allows AI clients and service providers to evolve independently while remaining interoperable.

---

# Simple Analogy

Imagine electricity.

Every country has appliances.

```
TV

Computer

Fridge

Phone Charger
```

Without standards:

Every appliance needs a unique socket.

Impossible.

Instead:

We have standardized plugs.

```
Device

↓

Power Socket

↓

Electricity
```

MCP is the standardized socket for AI.

---

# Another Analogy

Imagine web browsers.

Every website doesn't create its own browser.

Instead:

```
Website

↓

HTTP

↓

Browser
```

HTTP is the protocol.

Similarly:

```
Tool

↓

MCP

↓

AI
```

---

# Core Idea

MCP separates:

```
AI Intelligence

from

External Capabilities
```

The model focuses on reasoning.

The server provides capabilities.

---

# MCP Components

A typical MCP ecosystem consists of:

```
+--------------------+
| AI Client          |
| (ChatGPT, Claude,  |
| IDE, Agent, etc.)  |
+---------+----------+
          |
          | MCP
          |
+---------v----------+
| MCP Server         |
+---------+----------+
          |
   +------+------+------+
   |      |      |      |
 Tools Resources Prompts
```

### AI Client

The application that uses an AI model and communicates with MCP servers.

Examples:

* AI assistants
* IDE extensions
* autonomous agents
* automation platforms

---

### MCP Server

Exposes capabilities in a standardized way.

Examples:

* Docker server
* Git server
* Linux server
* Database server

---

### Tools

Actions that perform work.

Examples:

```
restart_container()

commit_git()

create_user()

run_command()
```

---

### Resources

Structured data that AI can read.

Examples:

```
config.yaml

README.md

Database schema

Log files

System metrics
```

Resources provide information without necessarily performing an action.

---

### Prompts

Reusable prompt templates exposed by the server.

Examples:

* Generate release notes
* Summarize logs
* Explain a schema
* Review code

Prompts let servers provide domain-specific guidance to AI clients.

---

# High-Level Request Flow

```
User

↓

AI Client

↓

MCP Server

↓

Tool

↓

Linux

↓

Result

↓

AI Client

↓

User
```

The AI doesn't directly SSH into Linux.

It asks the MCP server to perform an allowed action.

---

# Real-World Example

A user asks:

> Restart the Docker container named `redis-cache`.

The interaction looks like this:

```
User
  │
  ▼
AI Client
  │
  │ "I need a tool that restarts Docker containers."
  ▼
MCP Server
  │
  ▼
restart_container("redis-cache")
  │
  ▼
Docker Engine
  │
  ▼
Success
  │
  ▼
AI Client
  │
  ▼
User
```

Notice that the AI client doesn't need to know the Docker API details—it relies on the MCP server's standardized interface.

---

# Why This Matters

Because one AI client can now work with many servers.

```
Claude
ChatGPT
Cursor
VS Code
Open-source Agents

        │

        ▼

     MCP

        │

────────────────────────

Linux Server

Docker Server

Git Server

Database Server

Filesystem Server
```

One protocol.

Many tools.

---

# Integration with Previous Repositories

Everything you've built so far becomes reusable through MCP.

| Previous Repository         | Contribution to MCP                                   |
| --------------------------- | ----------------------------------------------------- |
| Python Production Template  | Production-quality project structure                  |
| Async Python Lab            | Concurrent tool execution                             |
| FastAPI Enterprise Template | Patterns for APIs and service design                  |
| Docker Production Template  | Containerized MCP servers                             |
| Database Foundation         | Data-backed tools and resources                       |
| Redis Streams Lab           | Event-driven workflows triggered by MCP tools         |
| Event Driven Python         | Asynchronous processing after tool execution          |
| Local AI Lab                | Local models acting as MCP clients                    |
| AI Tool Calling             | Tool design and validation concepts reused inside MCP |

---

# Common Beginner Mistakes

### ❌ Mistake 1

Thinking MCP replaces APIs.

It doesn't.

MCP **uses** APIs and other mechanisms behind the scenes.

---

### ❌ Mistake 2

Thinking MCP is only for LLMs.

Any AI client that supports the protocol can use it.

---

### ❌ Mistake 3

Thinking MCP is a framework.

It is a **protocol**—a standardized way for clients and servers to communicate.

---

### ❌ Mistake 4

Assuming tools are the only capability.

Resources and prompts are equally important parts of the protocol.

---

# Practical Exercise

Draw an architecture for an AI assistant that can:

* list Docker containers
* read Git status
* open a configuration file
* summarize application logs

Identify:

* the AI client
* the MCP server(s)
* the tools required
* the resources that could be read
* where prompts might be useful

---

# Skills Gained

After this chapter, you can:

* Explain what MCP is and why it exists.
* Describe the problems it solves.
* Identify the roles of AI clients, MCP servers, tools, resources, and prompts.
* Understand how MCP builds on your previous work in AI Tool Calling.
* Recognize why MCP enables reusable, interoperable AI systems.

---

# Chapter Summary

In this chapter, we introduced the **Model Context Protocol (MCP)** as a standardized way for AI applications to interact with external capabilities. Rather than building custom integrations for every model and every service, MCP defines a common protocol through which AI clients can discover and invoke tools, access resources, and use reusable prompts. This reduces integration complexity, improves interoperability, and provides a strong foundation for scalable AI infrastructure.

---

# AI Infrastructure Architect Note

Your **AI Tool Calling** repository taught you **how an AI executes tools**.

This repository teaches you **how those tools are standardized, discovered, and shared across different AI clients**.

Think of the progression like this:

```
Local AI Lab
        ↓
AI Tool Calling
        ↓
Simple MCP Server
        ↓
Infrastructure MCP Servers
        ↓
AI Platform
        ↓
Enterprise AI Infrastructure
```

This shift—from isolated tool execution to standardized capability exposure—is what enables you to build reusable AI infrastructure rather than one-off AI applications.
