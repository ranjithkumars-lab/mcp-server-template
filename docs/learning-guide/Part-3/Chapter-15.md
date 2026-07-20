# Repository #9 — Simple MCP Server

# Part III — Production Engineering

# Chapter 15 — Testing

---

# Learning Objectives

By the end of this chapter, you will understand:

* Why testing is essential for MCP servers
* Different levels of testing
* Unit, Integration, End-to-End, and Performance testing
* Testing Tools, Resources, and Prompts
* Mocking external systems
* Testing security and error handling
* Test automation
* Continuous Integration (CI)
* Production-grade testing strategy

---

# AI Infrastructure Architect Mindset

Many developers stop after seeing:

```text
✓ It works.
```

An AI Infrastructure Architect asks:

> **"Can I prove it still works tomorrow?"**

Testing is not about proving your code works once.

It is about ensuring it **continues to work** as the system evolves.

For an MCP Server that may expose hundreds of Tools to multiple AI clients, automated testing is non-negotiable.

---

# Why Testing Matters

Imagine your Docker MCP Server exposes:

```text id="mcp15-001"
restart_container()

↓

stop_container()

↓

build_image()

↓

remove_image()
```

A small code change accidentally breaks:

```text
restart_container()
```

Without tests:

```text id="mcp15-002"
Deploy

↓

Production

↓

Customer Discovers Bug
```

With tests:

```text id="mcp15-003"
Code Change

↓

Run Tests

↓

Failure Detected

↓

Fix Before Deployment
```

Testing protects production.

---

# Testing Pyramid

Enterprise systems use multiple layers of testing.

```text id="mcp15-004"
              Manual Tests
            (Few)

          End-to-End Tests

      Integration Tests

    Unit Tests
(Most Numerous)
```

Each layer serves a different purpose.

---

# Testing Architecture

```text id="mcp15-005"
               MCP Server

        ┌─────────┼──────────┐

        ▼         ▼          ▼

     Tools    Resources   Prompts

        ▼         ▼          ▼

     Services

        ▼

     Adapters

        ▼

 Infrastructure
```

Every layer should be tested.

---

# Unit Testing

Unit tests verify one small component in isolation.

Example:

```text id="mcp15-006"
restart_container()

↓

Mock Docker Service

↓

Verify Result
```

No real Docker daemon is required.

---

# Unit Test Scope

Test:

* validation
* business rules
* utility functions
* service logic
* prompt generation
* resource formatting

Do **not** test Docker, PostgreSQL, or Linux itself.

---

# Example Unit Test Flow

```text id="mcp15-007"
Tool

↓

Mock Service

↓

Expected Response
```

The test focuses only on the Tool's behavior.

---

# Integration Testing

Integration tests verify multiple components working together.

Example:

```text id="mcp15-008"
Tool

↓

Service

↓

Adapter

↓

Docker SDK (Test Environment)
```

Now the layers communicate with each other.

---

# End-to-End Testing

End-to-End (E2E) tests validate the complete system.

```text id="mcp15-009"
AI Client

↓

MCP Protocol

↓

Server

↓

Docker

↓

Result
```

This is the closest simulation of real-world usage.

---

# Performance Testing

Production servers must handle load.

Example:

```text id="mcp15-010"
100 Clients

↓

1000 Tool Requests

↓

Measure

Latency

Errors

Throughput
```

Performance testing reveals bottlenecks before production.

---

# Testing Tools

Every Tool should verify:

* Input validation
* Successful execution
* Expected output
* Error conditions
* Permission checks
* Timeout handling

Example:

```text id="mcp15-011"
restart_container()

↓

Container Exists

↓

Success
```

And:

```text id="mcp15-012"
restart_container()

↓

Container Missing

↓

Structured Error
```

Both scenarios are important.

---

# Testing Resources

Resources should verify:

* Correct URI handling
* Structured output
* Dynamic data retrieval
* Read-only behavior
* Authorization (if required)

Example:

```text id="mcp15-013"
system://cpu

↓

Return Metrics

↓

No Side Effects
```

---

# Testing Prompts

Prompt testing is often overlooked.

Verify:

* Template rendering
* Required parameters
* Output consistency
* Missing parameter handling

Example:

```text id="mcp15-014"
Input

↓

Prompt Template

↓

Expected Prompt
```

The prompt itself becomes a testable artifact.

---

# Mocking

Production systems depend on external infrastructure.

Testing should avoid those dependencies whenever possible.

Instead:

```text id="mcp15-015"
Tool

↓

Mock Service

↓

Fake Docker

↓

Expected Response
```

Mocking makes tests:

* fast
* repeatable
* deterministic

---

# Test Repository Structure

```text id="mcp15-016"
tests/

├── unit/
│
├── integration/
│
├── e2e/
│
├── performance/
│
├── fixtures/
│
└── conftest.py
```

This mirrors the application structure and scales well.

---

# Test Data

Never depend on production systems.

Use:

```text id="mcp15-017"
Fixtures

↓

Mock Responses

↓

Sample Logs

↓

Test Containers
```

Good test data is:

* predictable
* isolated
* repeatable

---

# Testing Error Handling

Every error path should be tested.

Example:

```text id="mcp15-018"
Docker Offline

↓

Expected Error

↓

Correct Log

↓

Correct Response
```

If you only test success, your system isn't production-ready.

---

# Testing Security

Security deserves dedicated tests.

Verify:

```text id="mcp15-019"
Authentication

Authorization

Permission Checks

Input Validation

Rate Limiting
```

Example:

```text id="mcp15-020"
Unauthorized User

↓

Restart Tool

↓

Permission Denied
```

The Tool must never execute.

---

# Testing Configuration

Verify:

* Missing environment variables
* Invalid values
* Default values
* Startup validation

Configuration bugs often prevent applications from starting correctly.

---

# Continuous Integration

Testing should happen automatically.

```text id="mcp15-021"
Developer Pushes Code

↓

GitHub Actions

↓

Run Tests

↓

Pass?

↓

Deploy
```

If tests fail:

```text
Deployment Stops
```

Automation prevents broken code from reaching production.

---

# Test Coverage

Coverage measures how much code is exercised by tests.

High coverage is useful—but not the goal.

Prefer:

```text id="mcp15-022"
Meaningful Tests

>

100% Coverage
```

A few well-designed tests often provide more value than many superficial ones.

---

# Enterprise Testing Pipeline

```text id="mcp15-023"
Developer

↓

Unit Tests

↓

Integration Tests

↓

Security Tests

↓

Performance Tests

↓

Package

↓

Deploy
```

Every stage increases confidence.

---

# Testing Lifecycle

```text id="mcp15-024"
Write Code

↓

Write Test

↓

Run Test

↓

Fix

↓

Repeat

↓

Commit
```

Testing should be part of development—not an afterthought.

---

# Integration with Previous Repositories

| Repository                  | Contribution                             |
| --------------------------- | ---------------------------------------- |
| Python Production Template  | Project organization and test tooling    |
| Python CI Template          | Automated test execution in CI pipelines |
| FastAPI Enterprise Template | API and service testing patterns         |
| Docker Production Template  | Containerized integration tests          |
| AI Tool Calling             | Tool validation and execution testing    |
| Configuration Management    | Configuration validation tests           |
| Error Handling              | Failure scenario verification            |

This chapter brings together many practices you've already learned into a comprehensive testing strategy.

---

# Common Beginner Mistakes

### ❌ Mistake 1

Only testing successful scenarios.

**Better:** Test failures, edge cases, and invalid inputs as well.

---

### ❌ Mistake 2

Using production services during unit tests.

**Better:** Mock external dependencies.

---

### ❌ Mistake 3

Skipping prompt testing.

**Better:** Treat prompts as versioned assets with expected outputs.

---

### ❌ Mistake 4

Writing tests after deployment.

**Better:** Run automated tests before every release.

---

### ❌ Mistake 5

Chasing 100% code coverage.

**Better:** Focus on meaningful, risk-based tests that verify important behaviors.

---

# Practical Exercise

Design the testing strategy for a **Git MCP Server**.

Create test cases for:

### Tools

* `create_branch`
* `merge_branch`
* `delete_branch`

### Resources

* `git://status`
* `git://history`

### Prompts

* Generate Release Notes
* Explain Merge Conflict

For each capability, define:

* Unit tests
* Integration tests
* End-to-End tests
* Failure scenarios
* Security tests

Finally, design the CI pipeline that runs these tests before deployment.

---

# Skills Gained

After completing this chapter, you can:

* Design a layered testing strategy for MCP servers.
* Differentiate unit, integration, end-to-end, and performance testing.
* Test Tools, Resources, and Prompts effectively.
* Mock external infrastructure for reliable tests.
* Validate security, configuration, and error handling.
* Integrate automated testing into CI pipelines.

---

# Chapter Summary

Testing is the quality assurance foundation of production MCP servers. A comprehensive strategy combines unit tests for isolated components, integration tests for layer interactions, end-to-end tests for complete workflows, and performance tests for scalability. By also testing security, configuration, prompts, and failure scenarios, you ensure that your MCP servers remain reliable, maintainable, and safe as they evolve.

---

# AI Infrastructure Architect Note

As your roadmap advances toward **Linux MCP**, **Docker MCP**, **Git MCP**, **Database MCP**, and the **Enterprise AI Infrastructure Platform**, every new capability increases the importance of automated testing.

A mature engineering workflow looks like this:

```text id="mcp15-025"
Write Code
     │
     ▼
Run Unit Tests
     │
     ▼
Run Integration Tests
     │
     ▼
Run Security & Performance Tests
     │
     ▼
CI Validation
     │
     ▼
Deploy with Confidence
```

Enterprise AI infrastructure is not judged solely by the number of capabilities it provides—it is judged by how confidently those capabilities can be changed without introducing regressions. Automated testing is what makes that confidence possible.
