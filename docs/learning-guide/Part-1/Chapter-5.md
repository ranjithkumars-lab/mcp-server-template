# Repository #9 — Simple MCP Server

# Part I — MCP Foundations

# Chapter 5 — MCP Resources, Tools, and Prompts

---

# Learning Objectives

By the end of this chapter, you will understand:

* The three fundamental capability types in MCP:

  * **Tools**
  * **Resources**
  * **Prompts**
* When to use each capability
* The differences between them
* How AI clients interact with them
* Real-world enterprise examples
* Best practices for designing MCP capabilities
* How these concepts will be implemented in later chapters

---

# AI Infrastructure Architect Mindset

One of the biggest misconceptions about MCP is:

> "MCP is just for exposing tools."

That's only **one-third** of the protocol.

An AI Infrastructure Architect thinks in terms of **capabilities**, not just functions.

MCP provides three distinct ways for servers to help AI clients:

```text
Capabilities

├── Tools
├── Resources
└── Prompts
```

Each serves a different purpose.

Understanding this distinction is the foundation of designing clean, reusable MCP servers.

---

# The Three Capability Types

```text
                MCP Server

        ┌─────────┼──────────┐
        ▼         ▼          ▼

      Tools   Resources   Prompts
```

| Capability | Purpose                          |
| ---------- | -------------------------------- |
| Tools      | Perform actions                  |
| Resources  | Provide data                     |
| Prompts    | Provide reusable AI instructions |

Think of them as:

* **Tools = Do**
* **Resources = Read**
* **Prompts = Think**

---

# The Restaurant Analogy

Imagine visiting a restaurant.

```text
Restaurant

Menu
Kitchen
Chef
```

Each maps naturally to MCP:

```text
Restaurant

↓

Resources
(Menu)

↓

Tools
(Kitchen)

↓

Prompts
(Chef's Recipe)
```

* The **menu** lets you read information.
* The **kitchen** performs work.
* The **recipe** tells the chef how to prepare something.

---

# What Are Tools?

Tools execute actions.

They change something or perform work.

Examples:

```python
restart_container()

git_commit()

create_user()

delete_file()

send_email()

run_command()
```

The AI asks:

> "Please do this."

The server performs the action.

---

# Tool Flow

```text
AI Client

↓

Tool Request

↓

MCP Server

↓

Business Logic

↓

Infrastructure

↓

Result
```

The tool has side effects.

Examples:

* Restart Docker
* Create Git branch
* Delete file
* Execute SQL
* Reboot server

---

# Real Enterprise Tool Examples

Linux MCP

```text
run_command()

system_reboot()

disk_cleanup()
```

---

Docker MCP

```text
restart_container()

stop_container()

build_image()
```

---

Git MCP

```text
commit()

merge_branch()

create_tag()
```

---

Database MCP

```text
create_database()

backup_database()

run_query()
```

All of these perform actions.

---

# What Are Resources?

Resources provide information.

They do **not** perform work.

Think of them as read-only knowledge.

Examples:

```text
README.md

config.yaml

Docker Logs

System Metrics

Database Schema

Application Logs
```

The AI asks:

> "Show me this information."

---

# Resource Flow

```text
AI Client

↓

Read Resource

↓

MCP Server

↓

Filesystem

↓

Return Data
```

Nothing changes.

The server simply returns information.

---

# Enterprise Resource Examples

Linux MCP

```text
/etc/os-release

/etc/fstab

CPU Information

Memory Usage

Disk Statistics
```

---

Git MCP

```text
README.md

CHANGELOG.md

Current Branch

Commit History
```

---

Docker MCP

```text
Container Logs

Container Configuration

Image Metadata
```

---

Database MCP

```text
Schema

Table List

Indexes

Views
```

These help the AI understand the environment before deciding whether to call a tool.

---

# Why Resources Matter

Suppose the AI wants to restart a container.

Should it do that immediately?

A better workflow is:

```text
Read Resource

↓

Check Container Status

↓

Healthy?

↓

Yes

↓

No Restart
```

or

```text
Read Logs

↓

Error Found

↓

Restart Tool
```

Resources allow the AI to make informed decisions.

---

# What Are Prompts?

Prompts are reusable AI instructions provided by the server.

Unlike tools, they don't perform actions.

Unlike resources, they aren't raw data.

They provide **structured guidance**.

Examples:

```text
Explain Docker Logs

Summarize Git History

Review Python Code

Generate Release Notes

Analyze Database Schema
```

The server provides domain expertise through reusable prompt templates.

---

# Prompt Flow

```text
AI Client

↓

Request Prompt

↓

MCP Server

↓

Prompt Template

↓

AI Model

↓

Response
```

The prompt shapes how the AI reasons about the task.

---

# Enterprise Prompt Examples

Linux MCP

```text
Analyze System Health

Explain Kernel Panic

Investigate Memory Usage
```

---

Docker MCP

```text
Explain Container Failure

Analyze Build Errors

Summarize Container Logs
```

---

Git MCP

```text
Generate Release Notes

Review Commit History

Explain Merge Conflict
```

---

Database MCP

```text
Explain Query Plan

Review Schema Design

Analyze Slow Query
```

Prompts capture best practices and domain knowledge that can be reused across clients.

---

# Comparing the Three

| Feature            | Tools                | Resources | Prompts                    |
| ------------------ | -------------------- | --------- | -------------------------- |
| Perform actions    | ✅                    | ❌         | ❌                          |
| Return information | ✅ (result of action) | ✅         | Sometimes (generated text) |
| Modify systems     | ✅                    | ❌         | ❌                          |
| Read-only          | ❌                    | ✅         | ✅                          |
| Guide AI reasoning | ❌                    | ❌         | ✅                          |

---

# Choosing the Right Capability

Suppose a user asks:

> "Why is my Docker container failing?"

Possible flow:

```text
Read Logs
(Resource)

↓

Analyze Logs
(Prompt)

↓

Restart Container
(Tool)

↓

Return Result
```

Notice how all three capabilities work together.

---

# Enterprise Example

Imagine an AI Operations Platform.

```text
                    User

                      │

                      ▼

                AI Client

                      │

              MCP Server

     ┌────────┼────────┼────────┐

     ▼        ▼        ▼

  Resources  Prompts  Tools

     ▼        ▼        ▼

  Logs     Best Practices Docker
  Metrics  Analysis       Linux
  Configs                 Git
```

The AI can:

1. Read system metrics.
2. Use an analysis prompt.
3. Execute a repair tool if necessary.

This creates intelligent, context-aware automation.

---

# Designing Good Tools

A good tool should:

* Perform one clear action.
* Have a well-defined purpose.
* Accept validated inputs.
* Return structured outputs.
* Handle errors gracefully.

Example:

```python
restart_container(container_name)
```

Better than:

```python
manage_everything()
```

Small, focused tools are easier to test and reuse.

---

# Designing Good Resources

A good resource should:

* Be read-only.
* Return structured or well-defined data.
* Have a stable identifier.
* Be easy to discover.
* Avoid hidden side effects.

Resources should never unexpectedly modify the system.

---

# Designing Good Prompts

A good prompt should:

* Solve a recurring reasoning task.
* Be domain-specific.
* Be reusable.
* Avoid embedding transient data.
* Produce consistent guidance across clients.

Think of prompts as reusable expertise packaged by the server.

---

# Integration with Previous Repositories

This chapter connects directly with your earlier work:

| Repository                  | Contribution                                                      |
| --------------------------- | ----------------------------------------------------------------- |
| AI Tool Calling             | Concepts of tool registration and execution become MCP Tools.     |
| Local AI Lab                | The AI model consumes resources and prompts to improve reasoning. |
| FastAPI Enterprise Template | Request validation and structured responses for tools.            |
| Database Foundation         | Exposing schemas and metadata as resources.                       |
| Docker Production Template  | Wrapping Docker operations as tools and logs as resources.        |

In the next repositories, you'll implement these capabilities in dedicated MCP servers.

---

# Common Beginner Mistakes

### ❌ Mistake 1

Using a tool to return read-only information.

**Better:** Expose it as a resource.

---

### ❌ Mistake 2

Embedding business logic inside prompts.

Prompts should guide reasoning, not replace application logic.

---

### ❌ Mistake 3

Creating one tool that performs many unrelated actions.

Prefer small, focused tools.

---

### ❌ Mistake 4

Making resources modify the system.

Resources should remain read-only.

---

### ❌ Mistake 5

Ignoring prompts.

Many developers only implement tools, missing the opportunity to provide reusable domain expertise.

---

# Practical Exercise

Design an MCP server for Docker.

Define:

### Tools

* Restart container
* Stop container
* Build image

### Resources

* Container logs
* Image metadata
* Docker daemon information

### Prompts

* Explain container failure
* Summarize build logs
* Recommend Docker optimizations

Explain why each capability belongs in its respective category.

---

# Skills Gained

After completing this chapter, you can:

* Distinguish between MCP Tools, Resources, and Prompts.
* Choose the appropriate capability for different use cases.
* Design focused, reusable MCP capabilities.
* Understand how AI clients combine these capabilities to solve complex tasks.
* Apply these concepts when building production-grade MCP servers.

---

# Chapter Summary

MCP organizes server functionality into three complementary capability types:

* **Tools** perform actions and modify or interact with systems.
* **Resources** expose read-only data that helps AI clients understand the environment.
* **Prompts** provide reusable instructions that guide AI reasoning for common domain-specific tasks.

Together, these capabilities enable AI clients to **observe (Resources), reason (Prompts), and act (Tools)** in a standardized, reusable way.

---

# AI Infrastructure Architect Note

These three capability types mirror the workflow of an experienced infrastructure engineer:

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

This **Observe → Analyze → Act** pattern is fundamental to modern AI operations, automation platforms, and autonomous agents.

As you continue through this roadmap, every MCP server you build—Linux, Docker, Git, Database, and eventually your Enterprise AI Platform—will follow this same design philosophy, making your infrastructure modular, reusable, and aligned with production-grade engineering practices.
