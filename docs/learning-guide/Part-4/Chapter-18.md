# Repository #9 — Simple MCP Server

# Part IV — Enterprise MCP

# Chapter 18 — Deployment (Docker)

---

# Learning Objectives

By the end of this chapter, you will understand:

* Why Docker is the preferred deployment model for MCP servers
* How to containerize an MCP server
* Production Docker architecture
* Multi-stage Docker builds
* Docker Compose for local development
* Environment configuration
* Health checks
* Resource limits
* Deployment best practices
* Preparing MCP servers for Kubernetes

---

# AI Infrastructure Architect Mindset

A beginner asks:

> "How do I run my MCP server?"

An AI Infrastructure Architect asks:

> "How do I deploy the same MCP server consistently across every environment?"

Docker solves this problem.

One container image can run on:

* Your laptop
* A test server
* An on-premises data center
* A cloud VM
* Kubernetes

The application remains identical.

---

# Why Docker?

Imagine deploying manually.

```text id="mcp18-001"
Install Python

↓

Install Dependencies

↓

Configure Environment

↓

Run Application
```

Now repeat this on:

* Developer machine
* QA server
* Production server

Eventually the environments drift apart.

Docker packages everything together.

---

# Container Architecture

```text id="mcp18-002"
+----------------------------+
| Docker Container           |
|                            |
| MCP Server                 |
| Python                     |
| Dependencies               |
| Configuration              |
+----------------------------+
```

The container becomes the deployment unit.

---

# Enterprise Deployment

```text id="mcp18-003"
Developer

↓

Git Repository

↓

CI Pipeline

↓

Docker Image

↓

Registry

↓

Production
```

Notice:

The code is never copied directly to production.

The container image is deployed instead.

---

# Repository Structure

```text id="mcp18-004"
simple-mcp-server/

├── Dockerfile
├── docker-compose.yml
├── .dockerignore
├── .env.example
├── app/
├── tests/
└── pyproject.toml
```

Docker-related files live at the project root.

---

# Multi-Stage Docker Build

Production images should be as small and secure as possible.

Example structure:

```dockerfile id="mcp18-005"
FROM python:3.13-slim AS builder

WORKDIR /build

COPY pyproject.toml .
COPY app/ app/

RUN pip install .

FROM python:3.13-slim

WORKDIR /app

COPY --from=builder /usr/local /usr/local
COPY app/ app/

CMD ["python", "-m", "app.server"]
```

Benefits:

* Smaller images
* Faster deployments
* Reduced attack surface

---

# Docker Build Flow

```text id="mcp18-006"
Source Code

↓

Docker Build

↓

Image

↓

Registry

↓

Deployment
```

The same image is promoted through environments.

---

# Docker Compose

Docker Compose is useful for local development and integration testing.

Example architecture:

```text id="mcp18-007"
Docker Compose

│

├── MCP Server

├── PostgreSQL

├── Redis

└── Monitoring
```

Everything starts with one command.

---

# Container Configuration

Containers should receive configuration through environment variables.

Example:

```text id="mcp18-008"
HOST

PORT

LOG_LEVEL

TRANSPORT

DATABASE_URL
```

Never rebuild an image just to change configuration.

---

# Container Networking

Example:

```text id="mcp18-009"
AI Client

↓

Docker Network

↓

MCP Server

↓

Docker Network

↓

PostgreSQL
```

Containers communicate over isolated networks rather than relying on localhost assumptions.

---

# Health Checks

Production containers should report their health.

```text id="mcp18-010"
Container

↓

Health Check

↓

Healthy

or

Unhealthy
```

Docker and orchestration platforms can restart unhealthy containers automatically.

---

# Readiness vs Liveness

These concepts are often confused.

### Liveness

```text id="mcp18-011"
Is the process alive?
```

If not:

Restart it.

---

### Readiness

```text id="mcp18-012"
Can the server accept requests?
```

Examples:

* Database connected
* Configuration loaded
* MCP server initialized

A process may be alive but not yet ready.

---

# Resource Limits

Containers should have explicit limits.

Example:

```text id="mcp18-013"
CPU

Memory

Open Files

Connections
```

Resource limits protect the host and improve predictability.

---

# Logging

Containers should write logs to:

```text id="mcp18-014"
stdout

stderr
```

Avoid writing application logs to arbitrary files inside the container.

This integrates naturally with container platforms and centralized logging systems.

---

# Secrets

Do not bake secrets into images.

Bad:

```dockerfile id="mcp18-015"
ENV DATABASE_PASSWORD=password123
```

Better:

```text id="mcp18-016"
Secret Manager

↓

Environment Variables

↓

Application
```

The image should remain reusable across environments.

---

# Deployment Lifecycle

```text id="mcp18-017"
Build

↓

Test

↓

Scan

↓

Push Image

↓

Deploy

↓

Health Check

↓

Ready
```

Security scanning and automated tests should occur before deployment.

---

# Scaling Containers

One container:

```text id="mcp18-018"
AI Client

↓

One MCP Server
```

Production:

```text id="mcp18-019"
AI Clients

↓

Load Balancer

↓

MCP Server 1

MCP Server 2

MCP Server 3
```

Horizontal scaling increases availability and throughput.

---

# Docker Image Best Practices

A production image should:

* Use a minimal base image.
* Pin dependency versions.
* Avoid running as the root user where possible.
* Include only required files.
* Be reproducible.
* Be scanned for vulnerabilities.

These practices improve both security and reliability.

---

# Preparing for Kubernetes

Docker is often the packaging format.

Kubernetes becomes the orchestration platform.

```text id="mcp18-020"
Docker Image

↓

Kubernetes Deployment

↓

Pods

↓

Services

↓

Ingress
```

Understanding Docker is the first step toward cloud-native deployments.

---

# Enterprise Deployment Architecture

```text id="mcp18-021"
                AI Client

                     │

              Load Balancer

                     │

      ┌──────────────┼──────────────┐

      ▼              ▼              ▼

 MCP Server 1   MCP Server 2   MCP Server 3

      │              │              │

      └──────────────┼──────────────┘

                     ▼

               Shared Database

                     ▼

                  Monitoring
```

Each container is identical.

Scaling is achieved by adding more instances.

---

# Integration with Previous Repositories

| Repository                 | Contribution                        |
| -------------------------- | ----------------------------------- |
| Docker Production Template | Containerization best practices     |
| Python Production Template | Packaging and dependency management |
| Configuration Management   | Environment-based configuration     |
| Logging                    | Container-friendly logging          |
| Observability              | Health checks and telemetry         |

This chapter applies those concepts specifically to MCP servers.

---

# Common Beginner Mistakes

### ❌ Mistake 1

Installing dependencies manually on production servers.

**Better:** Build a Docker image once and deploy it everywhere.

---

### ❌ Mistake 2

Embedding secrets inside the image.

**Better:** Inject secrets at runtime through secure configuration.

---

### ❌ Mistake 3

Running containers without health checks.

**Better:** Implement liveness and readiness checks.

---

### ❌ Mistake 4

Writing logs only to files inside the container.

**Better:** Write logs to `stdout` and `stderr` for container-native logging.

---

### ❌ Mistake 5

Building large images with unnecessary tools and files.

**Better:** Use multi-stage builds and minimal runtime images.

---

# Practical Exercise

Design the Docker deployment for a **Git MCP Server**.

Include:

### Dockerfile

* Multi-stage build
* Minimal runtime image
* Non-root execution (where appropriate)

### Docker Compose

* Git MCP Server
* Redis
* PostgreSQL
* Monitoring stack

### Environment Variables

* Transport
* Logging
* Database
* Redis
* Feature flags

### Health Checks

* Liveness
* Readiness

### Resource Limits

* CPU
* Memory

Draw the deployment architecture and explain how the same image moves from development to production.

---

# Skills Gained

After completing this chapter, you can:

* Containerize MCP servers using Docker.
* Design production-ready Docker images.
* Configure containers through environment variables.
* Implement health checks and resource limits.
* Prepare MCP servers for Kubernetes deployment.
* Apply enterprise containerization best practices.

---

# Chapter Summary

Docker provides a consistent, portable deployment model for MCP servers, enabling the same application image to run across development, testing, and production environments. By using multi-stage builds, externalized configuration, health checks, structured logging, and resource limits, you create secure and efficient containerized services that are ready for orchestration platforms such as Kubernetes.

---

# AI Infrastructure Architect Note

At this stage of your roadmap, you've transformed an MCP server from source code into a deployable production service.

The deployment lifecycle now looks like this:

```text id="mcp18-022"
Write Code
     │
     ▼
Run Tests
     │
     ▼
Build Docker Image
     │
     ▼
Security Scan
     │
     ▼
Push to Registry
     │
     ▼
Deploy
     │
     ▼
Health Checks
     │
     ▼
Serve AI Clients
```

This workflow will become the standard for every future repository—**Linux MCP**, **Docker MCP**, **Git MCP**, **Database MCP**, and ultimately your **Enterprise AI Infrastructure Platform**. In the next chapter, you'll build on this foundation by learning **Scaling MCP Servers**, enabling your services to handle increasing numbers of AI clients while maintaining performance and reliability.
