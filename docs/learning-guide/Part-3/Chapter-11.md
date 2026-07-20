# Repository #9 — Simple MCP Server

# Part III — Production Engineering

# Chapter 11 — Configuration Management

---

# Learning Objectives

By the end of this chapter, you will understand:

* Why configuration management is critical for MCP servers
* The difference between **configuration** and **code**
* Environment-based configuration
* Configuration hierarchy and precedence
* Secrets management
* Production configuration architecture
* Configuration validation
* Best practices for enterprise deployments

---

# AI Infrastructure Architect Mindset

One of the fastest ways to create an unreliable system is to hardcode operational settings.

A beginner might write:

```python
HOST = "localhost"
PORT = 8000
API_KEY = "abc123"
DEBUG = True
```

This works on their laptop—but fails everywhere else.

An AI Infrastructure Architect follows one rule:

> **Code defines behavior. Configuration defines the environment.**

The same code should run in:

* Development
* Testing
* Staging
* Production

Only the configuration changes.

---

# Why Configuration Matters

Imagine deploying your MCP server to three environments:

```text
Developer Laptop

↓

Testing Server

↓

Production Cluster
```

Each environment needs different values:

| Setting     | Development  | Production    |
| ----------- | ------------ | ------------- |
| Host        | localhost    | 0.0.0.0       |
| Port        | 8000         | 8080          |
| Log Level   | DEBUG        | INFO          |
| Docker Host | Local Docker | Remote Docker |
| Database    | SQLite       | PostgreSQL    |

Without configuration management, you'd have to edit the code before every deployment.

---

# Code vs Configuration

Never hardcode environment-specific values.

❌ Bad

```python
DATABASE_URL = "postgres://admin:password@db-server/prod"
```

✅ Better

```python
DATABASE_URL = os.getenv("DATABASE_URL")
```

The code remains the same.

Only the environment changes.

---

# Configuration Architecture

```text
                    MCP Server

                        │

                        ▼

                Configuration Layer

                        │

        ┌───────────────┼───────────────┐

        ▼               ▼               ▼

    Environment      Config File     Secrets

        │               │               │

        └───────────────┼───────────────┘

                        ▼

                Application Settings
```

Every component reads configuration from one centralized place.

---

# Repository Structure

```text
app/

config.py

.env.example

.env

pyproject.toml
```

Only `config.py` should know how configuration is loaded.

The rest of the application simply imports configuration values.

---

# Central Configuration Module

Example:

```python
# config.py

from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    app_name: str = "Simple MCP Server"
    host: str = "127.0.0.1"
    port: int = 8000
    log_level: str = "INFO"

    model_config = {
        "env_file": ".env"
    }


settings = Settings()
```

Every other module imports:

```python
from app.config import settings
```

This keeps configuration centralized and type-safe.

---

# Environment Variables

Typical `.env.example`

```text
APP_NAME=Simple MCP Server

HOST=127.0.0.1

PORT=8000

LOG_LEVEL=INFO

TRANSPORT=stdio

DEBUG=false
```

Never commit the real `.env` file to version control.

Commit only `.env.example`.

---

# Configuration Categories

A production MCP server usually has several categories of configuration.

```text
Configuration

├── Application
├── Transport
├── Logging
├── Security
├── Infrastructure
├── Feature Flags
└── Timeouts
```

---

## Application

```text
APP_NAME

VERSION

ENVIRONMENT

DEBUG
```

---

## Transport

```text
TRANSPORT

HOST

PORT

MAX_CONNECTIONS
```

---

## Logging

```text
LOG_LEVEL

LOG_FORMAT

LOG_FILE
```

---

## Security

```text
API_KEYS

AUTH_ENABLED

TLS_ENABLED
```

---

## Infrastructure

```text
DOCKER_HOST

DATABASE_URL

REDIS_URL
```

---

## Feature Flags

```text
ENABLE_GIT

ENABLE_DOCKER

ENABLE_DATABASE
```

These allow capabilities to be enabled or disabled without changing code.

---

## Timeouts

```text
REQUEST_TIMEOUT

TOOL_TIMEOUT

RESOURCE_TIMEOUT
```

Timeouts should always be configurable.

---

# Configuration Flow

```text
Environment Variables

↓

config.py

↓

Settings Object

↓

Services

↓

Tools

↓

Infrastructure
```

Notice that Tools never read environment variables directly.

They consume configuration through the centralized settings object.

---

# Configuration Validation

Configuration should be validated at startup.

Example:

```text
Load Configuration

↓

Validate Types

↓

Validate Required Values

↓

Server Starts
```

If validation fails, the server should stop immediately rather than running with invalid settings.

---

# Secrets Management

Not all configuration is equal.

Separate **configuration** from **secrets**.

Configuration:

```text
PORT=8000

LOG_LEVEL=INFO

DEBUG=false
```

Secrets:

```text
DATABASE_PASSWORD

API_TOKEN

PRIVATE_KEY
```

Secrets require stronger protection.

---

# Production Secret Sources

Enterprise systems typically obtain secrets from dedicated secret managers rather than plain text files.

Examples include:

```text
Cloud Secret Manager

↓

HashiCorp Vault

↓

Kubernetes Secrets

↓

Environment Variables
```

The MCP server should read secrets through configuration, not hardcode them.

---

# Configuration Precedence

Multiple sources may define the same value.

A common precedence order is:

```text
Command-Line Arguments

↓

Environment Variables

↓

.env File

↓

Default Values
```

The highest-priority source wins.

This provides flexibility across different deployment environments.

---

# Multi-Environment Configuration

```text
Development

↓

.env.development

↓

Testing

↓

.env.testing

↓

Production

↓

Environment Variables / Secret Manager
```

The application code remains unchanged.

---

# Feature Flags

Suppose your platform isn't ready to expose Docker tools.

Instead of removing code:

```text
ENABLE_DOCKER=false
```

The server simply doesn't register Docker capabilities.

```text
Configuration

↓

Feature Enabled?

↓

Yes → Register Tool

No → Skip Tool
```

Feature flags simplify staged rollouts.

---

# Example Startup Sequence

```text
Start Server

↓

Load Configuration

↓

Validate Configuration

↓

Initialize Logging

↓

Initialize Services

↓

Register Tools

↓

Register Resources

↓

Register Prompts

↓

Server Ready
```

Configuration is loaded before anything else.

---

# Integration with Previous Repositories

This chapter builds upon:

| Repository                  | Contribution                                |
| --------------------------- | ------------------------------------------- |
| Python Production Template  | Environment management and project settings |
| FastAPI Enterprise Template | Centralized configuration pattern           |
| Docker Production Template  | Container environment variables             |
| Redis Streams Lab           | Configurable Redis connections              |
| Local AI Lab                | Model selection through configuration       |

The same configuration philosophy applies across every production service you'll build.

---

# Common Beginner Mistakes

### ❌ Mistake 1

Hardcoding hostnames, ports, or credentials.

**Better:** Read them from configuration.

---

### ❌ Mistake 2

Accessing environment variables throughout the codebase.

**Better:** Centralize configuration in a settings module.

---

### ❌ Mistake 3

Committing secrets to Git.

**Better:** Use `.env.example` and a secret management solution for production.

---

### ❌ Mistake 4

Skipping configuration validation.

**Better:** Validate settings during startup and fail fast if they're invalid.

---

### ❌ Mistake 5

Mixing configuration with business logic.

**Better:** Keep configuration loading separate from application behavior.

---

# Practical Exercise

Design the configuration for a **Docker MCP Server**.

Include:

* Application settings
* Transport settings
* Logging settings
* Docker connection settings
* Security settings
* Feature flags
* Timeout values

Then define:

* Which values belong in `.env.example`
* Which values should come from a secret manager
* Which values can safely have defaults

---

# Skills Gained

After completing this chapter, you can:

* Design centralized configuration for MCP servers.
* Separate configuration from code.
* Use environment-based configuration safely.
* Manage secrets appropriately.
* Validate configuration before startup.
* Build configuration systems suitable for enterprise deployments.

---

# Chapter Summary

Configuration management is the foundation of production-ready MCP servers. By centralizing settings, separating configuration from code, validating values at startup, and protecting secrets, you create applications that can be deployed consistently across development, testing, and production environments. A disciplined configuration strategy also enables feature flags, flexible deployments, and secure operations without changing application code.

---

# AI Infrastructure Architect Note

As your roadmap progresses—from **Simple MCP Server** to **Linux MCP**, **Docker MCP**, **Git MCP**, **Database MCP**, and eventually the **Enterprise AI Infrastructure Platform**—configuration becomes one of the most valuable architectural assets.

Think of configuration as the **control panel** for your platform:

```text
             Configuration
                  │
      ┌───────────┼───────────┐
      ▼           ▼           ▼
   Transport   Security   Features
      │           │           │
      └───────────┼───────────┘
                  ▼
            MCP Server
```

A well-designed configuration system lets you deploy the **same codebase** across every environment with confidence. In enterprise engineering, that's not just a convenience—it's a fundamental requirement for reliable, scalable AI infrastructure.
