# Repository #9 — Simple MCP Server

# Part IV — Enterprise MCP

# Chapter 16 — Authentication & Authorization

---

# Learning Objectives

By the end of this chapter, you will understand:

* The difference between Authentication and Authorization
* Why enterprise MCP servers require both
* Authentication mechanisms for MCP servers
* Authorization models
* Role-Based Access Control (RBAC)
* Attribute-Based Access Control (ABAC)
* Tool-level permissions
* Resource and Prompt authorization
* Enterprise security architecture
* Best practices for production deployments

---

# AI Infrastructure Architect Mindset

One of the biggest mistakes beginners make is believing:

> "If the client connected successfully, it should be allowed to do everything."

Enterprise systems never work this way.

Authentication only answers:

> **Who are you?**

Authorization answers:

> **What are you allowed to do?**

These are completely different problems.

---

# Authentication vs Authorization

Think of entering an office building.

```text id="mcp16-001"
Employee Badge

↓

Security Guard

↓

Identity Verified
```

This is **Authentication**.

Now imagine entering the server room.

```text id="mcp16-002"
Identity Verified

↓

Permission Check

↓

Server Room Access
```

This is **Authorization**.

Being an employee doesn't automatically grant access to every room.

The same principle applies to MCP servers.

---

# Enterprise Security Flow

```text id="mcp16-003"
Request

↓

Authenticate

↓

Identify User

↓

Authorize

↓

Permission Check

↓

Execute Tool

↓

Audit Log

↓

Response
```

Notice:

Authentication happens once.

Authorization happens for every protected operation.

---

# Why This Matters for MCP

Unlike a typical web application, MCP servers expose operational capabilities.

Examples:

```text id="mcp16-004"
Restart Containers

Delete Databases

Run Linux Commands

Deploy Applications

Read Configuration Files
```

Without proper authorization, an authenticated user could accidentally—or intentionally—cause significant damage.

---

# Authentication Architecture

```text id="mcp16-005"
AI Client

↓

Credentials

↓

Authentication Service

↓

Identity

↓

MCP Server
```

The server first establishes **who** the client is.

Only then can it evaluate permissions.

---

# Common Authentication Methods

Production MCP servers may support different authentication mechanisms depending on the deployment.

```text id="mcp16-006"
API Key

OAuth 2.0 / OpenID Connect

Mutual TLS (mTLS)

Single Sign-On (SSO)

Service Accounts
```

Each has different trade-offs.

---

## API Keys

Simple and common for service-to-service communication.

```text id="mcp16-007"
Client

↓

API Key

↓

Server

↓

Authenticated
```

Good for:

* Internal automation
* Development
* Trusted services

Not ideal as the only mechanism for large enterprise user-facing systems.

---

## OAuth 2.0 / OpenID Connect

Common for enterprise identity.

```text id="mcp16-008"
User

↓

Identity Provider

↓

Access Token

↓

MCP Server
```

Benefits:

* Centralized identity
* Token expiration
* User and group information
* Integration with enterprise identity providers

---

## Mutual TLS (mTLS)

Both client and server authenticate each other using certificates.

```text id="mcp16-009"
Client Certificate

⇄

Server Certificate
```

Often used in:

* Internal infrastructure
* Kubernetes
* Zero Trust architectures

---

# Authorization Architecture

Once identity is known:

```text id="mcp16-010"
Identity

↓

Permission Engine

↓

Allowed?

↓

Yes / No
```

Authorization decisions should be centralized and consistent.

---

# Role-Based Access Control (RBAC)

RBAC assigns permissions based on roles.

Example:

```text id="mcp16-011"
Administrator

↓

All Tools
```

```text id="mcp16-012"
Operator

↓

Restart Services

Read Logs
```

```text id="mcp16-013"
Viewer

↓

Resources Only
```

Roles simplify permission management.

---

# RBAC Example

| Role      | Tools             | Resources             | Prompts             |
| --------- | ----------------- | --------------------- | ------------------- |
| Admin     | All               | All                   | All                 |
| Operator  | Operational tools | Operational resources | Operational prompts |
| Developer | Git, Docker tools | Logs, metrics         | Development prompts |
| Viewer    | None              | Read-only             | Read-only prompts   |

---

# Attribute-Based Access Control (ABAC)

RBAC is sometimes too coarse.

ABAC considers additional attributes.

Example:

```text id="mcp16-014"
User

Department

Environment

Time

Resource

Risk Level
```

Decision:

```text id="mcp16-015"
Production?

↓

Working Hours?

↓

On-call Engineer?

↓

Allow
```

ABAC enables fine-grained policies.

---

# Tool Authorization

Every Tool should declare its required permission.

Example:

```text id="mcp16-016"
restart_container

↓

Permission

docker.restart
```

Another Tool:

```text id="mcp16-017"
delete_database

↓

Permission

database.admin
```

Authorization occurs before execution.

---

# Resource Authorization

Resources also require permissions.

Example:

Allowed:

```text id="mcp16-018"
system://cpu

system://memory
```

Restricted:

```text id="mcp16-019"
system://users

database://credentials
```

Read-only does **not** mean unrestricted.

---

# Prompt Authorization

Prompts may contain:

* operational procedures
* incident response playbooks
* deployment workflows
* internal security guidance

These should also be permission-controlled.

---

# Authorization Flow

```text id="mcp16-020"
Request

↓

Authenticate

↓

Resolve Identity

↓

Determine Role

↓

Evaluate Permissions

↓

Execute?

↓

Yes / No
```

If permission is denied, the Tool never runs.

---

# Enterprise Example

Suppose:

Alice

Role:

Developer

Requests:

```text id="mcp16-021"
restart_container
```

Permission check:

```text id="mcp16-022"
Developer

↓

docker.restart?

↓

Yes

↓

Execute
```

Now Alice requests:

```text id="mcp16-023"
delete_database
```

Permission check:

```text id="mcp16-024"
Developer

↓

database.admin?

↓

No

↓

Permission Denied
```

The operation is rejected before reaching the infrastructure.

---

# Permission Matrix

```text id="mcp16-025"
                Admin   Operator   Developer   Viewer

Run Commands      ✓         ✓          ✗          ✗

Restart Docker    ✓         ✓          ✓          ✗

Delete Database   ✓         ✗          ✗          ✗

Read Logs         ✓         ✓          ✓          ✓

View Metrics      ✓         ✓          ✓          ✓
```

Permission matrices make policies explicit and reviewable.

---

# Least Privilege

Every identity should receive:

```text id="mcp16-026"
Minimum

Required

Permissions
```

Never:

```text id="mcp16-027"
Administrator

By Default
```

Least privilege limits the impact of mistakes or compromised credentials.

---

# Audit Integration

Every authorization decision should be auditable.

Example:

```text id="mcp16-028"
Timestamp

Identity

Tool

Permission

Decision
```

This supports security investigations and compliance.

---

# Caching Authorization

In large systems:

```text id="mcp16-029"
Permission Check

↓

Cache Result

↓

Reuse

↓

Expiration
```

Caching improves performance while respecting policy freshness.

---

# Enterprise Architecture

```text id="mcp16-030"
                  AI Client

                      │

             Authentication

                      │

          Identity Provider

                      │

               Authorization

                      │

          Permission Service

                      │

                 MCP Server

                      │

            Tools / Resources / Prompts
```

Identity and authorization are often managed by dedicated services rather than embedded inside each MCP server.

---

# Integration with Previous Repositories

| Repository               | Contribution                                   |
| ------------------------ | ---------------------------------------------- |
| Python SSH Framework     | Authentication concepts                        |
| Linux Automation Toolkit | Permission-aware operations                    |
| AI Tool Calling          | Tool permission model                          |
| Security                 | Validation, audit logging, least privilege     |
| Configuration Management | Identity provider and credential configuration |

This chapter extends those concepts into a complete enterprise authorization model.

---

# Common Beginner Mistakes

### ❌ Mistake 1

Treating authentication as authorization.

**Better:** Verify identity first, then evaluate permissions.

---

### ❌ Mistake 2

Granting administrator privileges by default.

**Better:** Apply the principle of least privilege.

---

### ❌ Mistake 3

Checking permissions only at login.

**Better:** Authorize every sensitive Tool, Resource, and Prompt access.

---

### ❌ Mistake 4

Ignoring read-only resources.

**Better:** Protect sensitive Resources and Prompts just as carefully as Tools.

---

### ❌ Mistake 5

Scattering permission logic throughout the codebase.

**Better:** Centralize authorization policies and permission checks.

---

# Practical Exercise

Design the authentication and authorization model for a **Docker MCP Server**.

Define:

### Authentication

* API Keys for automation
* OAuth 2.0 for users
* Service accounts for CI/CD

### Roles

* Administrator
* DevOps Engineer
* Developer
* Viewer

### Tool Permissions

* `restart_container`
* `stop_container`
* `build_image`
* `remove_image`
* `prune_images`

### Resource Permissions

* Container logs
* Image metadata
* Docker daemon information

### Prompt Permissions

* Analyze container failure
* Review Dockerfile
* Deployment checklist

Create a permission matrix and describe the authorization flow from request to execution.

---

# Skills Gained

After completing this chapter, you can:

* Distinguish authentication from authorization.
* Design identity and permission models for MCP servers.
* Apply RBAC and understand where ABAC fits.
* Secure Tools, Resources, and Prompts with fine-grained permissions.
* Build audit-friendly authorization workflows.
* Apply least privilege principles in enterprise AI systems.

---

# Chapter Summary

Authentication and authorization are distinct but complementary pillars of MCP security. Authentication establishes identity, while authorization determines which capabilities that identity may access. Production MCP servers protect every Tool, Resource, and Prompt using explicit permission checks, least privilege, and centralized policy evaluation. Combined with auditing and secure identity management, these mechanisms enable safe operation of powerful AI-driven infrastructure.

---

# AI Infrastructure Architect Note

As your roadmap progresses into **Linux MCP**, **Docker MCP**, **Git MCP**, **Database MCP**, and later the **Enterprise AI Platform**, you'll discover that **identity becomes the foundation of trust**.

Every request should follow the same secure lifecycle:

```text id="mcp16-031"
Request
    │
    ▼
Authenticate
    │
    ▼
Identify
    │
    ▼
Authorize
    │
    ▼
Execute
    │
    ▼
Audit
```

This consistent pipeline ensures that powerful AI capabilities remain under human-defined control, enabling autonomous systems to operate safely within enterprise environments. The next chapter will build on this by exploring **Observability**, where you'll learn how to monitor, measure, and understand the behavior of MCP servers in production.
