# Repository #9 — Simple MCP Server

# Part II — Building an MCP Server

# Chapter 10 — Creating Prompts

---

# Learning Objectives

By the end of this chapter, you will understand:

* What MCP Prompts are
* Why Prompts are first-class MCP capabilities
* When to use Prompts instead of Tools or Resources
* How to create Prompts using the Python MCP SDK
* Static vs Dynamic Prompts
* Prompt arguments
* Prompt composition
* Production architecture for Prompts
* Best practices for enterprise Prompt design

---

# AI Infrastructure Architect Mindset

Many developers think prompts only exist inside an AI application.

An AI Infrastructure Architect thinks differently:

> **Prompts are reusable knowledge assets that belong to the platform—not individual applications.**

Instead of every AI client writing its own prompt:

```text id="mcp10-001"
Claude

Own Prompt

Cursor

Own Prompt

VS Code

Own Prompt
```

We expose reusable prompts from the MCP Server.

```text id="mcp10-002"
            MCP Server

               │

     ┌─────────┼─────────┐

     ▼         ▼         ▼

 Analyze    Summarize   Review
```

Now every client uses the same organizational knowledge.

---

# The Three MCP Capabilities

```text id="mcp10-003"
              MCP Server

        ┌────────┼────────┐

        ▼        ▼        ▼

     Tools   Resources   Prompts

        │        │        │

      Action    Read    Reason
```

Each capability has a unique purpose.

| Capability | Responsibility      |
| ---------- | ------------------- |
| Tools      | Execute actions     |
| Resources  | Provide information |
| Prompts    | Guide AI reasoning  |

---

# What is an MCP Prompt?

An MCP Prompt is a reusable prompt template exposed by an MCP Server.

Unlike:

* Tools → perform work
* Resources → provide data

Prompts provide:

* instructions
* workflows
* reasoning guidance
* domain expertise

They help AI clients solve recurring problems consistently.

---

# Why Prompts Matter

Imagine ten developers using ten AI clients.

Without MCP Prompts:

```text id="mcp10-004"
Developer A

Writes Prompt A

Developer B

Writes Prompt B

Developer C

Writes Prompt C
```

Every prompt is different.

Quality varies.

Knowledge becomes fragmented.

---

With MCP:

```text id="mcp10-005"
Company Prompt

↓

MCP Server

↓

Every AI Client
```

One reusable prompt.

Consistent results.

---

# Example

Suppose your organization wants AI to review Docker logs.

Instead of everyone writing:

> "Please analyze these Docker logs..."

The MCP Server exposes:

```text id="mcp10-006"
Analyze Docker Logs
```

Every AI client reuses it.

---

# Prompt Architecture

```text id="mcp10-007"
AI Client

↓

Request Prompt

↓

MCP Server

↓

Prompt Provider

↓

Prompt Template

↓

Return Prompt
```

Unlike Tools:

No infrastructure changes occur.

---

# Creating a Prompt

Using the Python MCP SDK:

```python
from mcp.server.fastmcp import FastMCP

mcp = FastMCP("Simple MCP")


@mcp.prompt()
def explain_error(error: str) -> str:
    return f"""
Explain the following error clearly:

{error}
"""
```

The prompt becomes discoverable through MCP.

---

# Static Prompt

Static prompts never change.

Example:

```python
@mcp.prompt()
def security_review() -> str:
    return """
Review this code for:

- Security
- Performance
- Reliability
"""
```

Every request returns the same template.

---

# Dynamic Prompt

Dynamic prompts accept arguments.

Example:

```python
@mcp.prompt()
def summarize_logs(logs: str) -> str:
    return f"""
Summarize these logs:

{logs}
"""
```

Each invocation generates a prompt customized for the supplied input.

---

# Prompt Parameters

Prompts often require context.

Example:

```text id="mcp10-008"
Prompt

↓

Repository Name

↓

Generate Release Notes
```

Another example:

```text id="mcp10-009"
Prompt

↓

System Metrics

↓

Analyze Health
```

Parameters make prompts flexible while keeping the underlying template reusable.

---

# Enterprise Prompt Examples

## Linux MCP

```text id="mcp10-010"
Analyze System Health

Investigate CPU Usage

Explain Kernel Panic

Troubleshoot Memory Leak
```

---

## Docker MCP

```text id="mcp10-011"
Analyze Container Logs

Explain Build Failure

Recommend Image Optimization

Review Dockerfile
```

---

## Git MCP

```text id="mcp10-012"
Generate Release Notes

Review Commit History

Explain Merge Conflict

Summarize Pull Request
```

---

## Database MCP

```text id="mcp10-013"
Explain Query Plan

Optimize SQL

Review Database Schema

Analyze Slow Query
```

Notice that none of these modify infrastructure.

They simply help the AI reason more effectively.

---

# Prompt Flow

Imagine:

User:

> Why is my application crashing?

Workflow:

```text id="mcp10-014"
User

↓

Read Resource

↓

Application Logs

↓

Request Prompt

↓

Analyze Logs

↓

AI Response
```

The prompt guides the AI's analysis.

---

# Combining Resources, Prompts, and Tools

The true power of MCP comes from combining all three capability types.

Example:

```text id="mcp10-015"
Read Logs
(Resource)

↓

Analyze Logs
(Prompt)

↓

Restart Container
(Tool)
```

This is a complete intelligent workflow.

---

# Prompt Repository Structure

```text
app/

prompts/

├── docker.py
├── linux.py
├── git.py
├── database.py
├── security.py
└── observability.py
```

Each file groups related prompt templates.

---

# Prompt Layer

```text id="mcp10-016"
Prompt

↓

Prompt Service

↓

Template

↓

Return Prompt
```

In simple projects, prompts may be straightforward functions.

In larger systems, you might introduce a prompt service responsible for loading templates, versioning them, or applying organization-specific policies.

---

# Prompt Design Principles

A good Prompt should:

* Have one clear objective.
* Be reusable.
* Accept parameters when needed.
* Avoid hardcoded environment-specific values.
* Produce consistent guidance.
* Be well documented.

---

# Bad Prompt

```text id="mcp10-017"
Do everything.
```

No context.

No structure.

Impossible to reuse.

---

# Good Prompt

```text id="mcp10-018"
Review Docker logs for:

- Errors

- Warnings

- Resource Issues

- Restart Recommendations

Provide findings in markdown.
```

Specific.

Reusable.

Consistent.

---

# Prompt Metadata

Every Prompt should include:

* Name
* Description
* Expected parameters
* Purpose
* Example usage

Example:

```text id="mcp10-019"
Prompt

Name

Analyze Docker Logs

Purpose

Help AI investigate failures.

Input

Log text

Output

Analysis instructions
```

Rich metadata helps AI clients discover and select the right prompt.

---

# Versioning Prompts

Enterprise prompts evolve over time.

Example:

```text id="mcp10-020"
Analyze Docker Logs

v1

↓

v2

↓

v3
```

Versioning enables gradual improvements without unexpectedly changing behavior for existing clients.

---

# Integration with Previous Repositories

| Repository                 | Contribution                        |
| -------------------------- | ----------------------------------- |
| Local AI Lab               | Prompts guide model reasoning       |
| AI Tool Calling            | Prompts complement tool execution   |
| Docker Production Template | Docker-specific prompt library      |
| Linux Automation Toolkit   | Operational troubleshooting prompts |
| Database Foundation        | Schema and SQL review prompts       |

Prompts become reusable organizational knowledge shared across all AI clients.

---

# Common Beginner Mistakes

### ❌ Mistake 1

Using a Tool when only reasoning is needed.

**Better:** Create a Prompt.

---

### ❌ Mistake 2

Embedding environment-specific values.

**Better:** Use parameters.

---

### ❌ Mistake 3

Writing extremely long prompts for every use case.

**Better:** Create focused prompt templates.

---

### ❌ Mistake 4

Duplicating prompts across applications.

**Better:** Centralize them in the MCP Server.

---

### ❌ Mistake 5

Treating prompts as temporary text.

**Better:** Treat prompts as versioned, reusable assets that evolve with your platform.

---

# Practical Exercise

Design a **Git MCP Server** exposing these Prompts:

* Generate Release Notes
* Review Pull Request
* Explain Merge Conflict
* Summarize Commit History
* Recommend Branch Cleanup

For each Prompt, define:

* Name
* Purpose
* Input parameters
* Expected output
* Example usage

Explain why each is implemented as a Prompt rather than a Tool or a Resource.

---

# Skills Gained

After completing this chapter, you can:

* Explain the purpose of MCP Prompts.
* Create static and dynamic prompts using the Python MCP SDK.
* Design reusable prompt templates.
* Organize prompts for enterprise-scale MCP servers.
* Combine Prompts with Resources and Tools to build intelligent workflows.

---

# Chapter Summary

MCP Prompts are reusable reasoning templates exposed by an MCP Server. Unlike Tools, they do not perform actions, and unlike Resources, they do not simply expose data. Instead, they encapsulate domain expertise and structured guidance that AI clients can reuse consistently across applications. Treating prompts as versioned platform assets leads to higher-quality, more maintainable AI systems.

---

# AI Infrastructure Architect Note

At this point, you've learned the complete capability model of an MCP server:

```text id="mcp10-021"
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

This **Observe → Analyze → Act** cycle is the foundation of autonomous AI systems, operational assistants, and enterprise automation platforms.

As you continue through the roadmap, every MCP server you build—whether for **Linux, Docker, Git, or Databases**—will expose these three capability types. Later, when you build **Planning Agents**, **Approval Engines**, and the **Enterprise AI Infrastructure Platform**, these capabilities will be orchestrated together to create intelligent, safe, and production-grade AI workflows.
