# Week 0 — Git & GitHub Professional Workflow

## AI Infrastructure Architect Learning Series

**Objective**

Before writing a single line of Python, build the engineering discipline used by professional software teams. This week establishes the Git and GitHub workflow that you will follow for every repository you create throughout this roadmap.

By the end of Week 0, you should be able to:

* Understand Git internally rather than memorizing commands.
* Manage repositories professionally.
* Collaborate using GitHub Flow.
* Write meaningful commit history.
* Version software correctly.
* Publish releases.
* Structure repositories like production-grade open-source projects.

---

# Chapter 1 — Git Architecture

## What is Git?

Git is a distributed version control system.

It tracks changes to files over time and allows developers to collaborate safely.

Git is **not** GitHub.

| Git                        | GitHub                     |
| -------------------------- | -------------------------- |
| Installed on your computer | Cloud hosting platform     |
| Tracks history             | Stores repositories online |
| Works offline              | Enables collaboration      |

---

## Git Architecture

Every Git operation revolves around four locations.

```text
Working Tree
      ↓
Staging Area
      ↓
Local Repository (.git)
      ↓
Remote Repository (GitHub)
```

### Working Tree

Your project files.

Example:

```text
main.py
README.md
config.py
```

Changes here are not yet part of Git history.

---

### Staging Area

The staging area is your packing table.

It allows you to decide exactly which changes belong in the next commit.

Benefits:

* Separate unrelated work
* Create clean history
* Easier reviews
* Easier debugging

---

### Local Repository

Stored inside:

```text
.git/
```

Contains:

* commit history
* branches
* tags
* configuration
* object database

---

### Remote Repository

Usually GitHub.

Allows:

* Backup
* Collaboration
* Pull Requests
* Releases
* CI/CD

---

# Chapter 2 — Professional Git Environment

Before starting development:

Install Git.

Configure identity.

```bash
git config --global user.name "Your Name"

git config --global user.email "your@email.com"
```

Verify:

```bash
git config --list
```

---

## Global vs Local Config

Global

Applies to every repository.

Local

Applies only to one repository.

---

## Important Files

Inside `.git`

```text
HEAD
config
objects/
refs/
hooks/
logs/
```

Git manages these automatically.

---

# Chapter 3 — Creating Your First Repository

Repository:

```text
git-professional-workflow
```

Workflow:

```text
Create Folder

↓

git init

↓

Create Project Files

↓

git add

↓

git commit

↓

Create GitHub Repository

↓

git remote add origin

↓

git push
```

---

Initial files:

```text
README.md

.gitignore

LICENSE

CHANGELOG.md
```

---

Useful commands:

```bash
git init

git status

git add .

git commit -m "chore: initial project setup"

git remote add origin <repository-url>

git push -u origin main
```

---

# Chapter 4 — Understanding Commits & Git History

A commit is **not a save**.

A commit is an immutable snapshot containing:

* project state
* author
* timestamp
* message
* parent reference
* unique SHA

Example history:

```text
A → B → C
```

---

## SHA Hash

Example:

```text
91d7e52...
```

Every commit has a unique identifier.

Changing any commit metadata or content results in a different hash.

---

## HEAD

HEAD answers one question:

> Where am I now?

Example:

```text
A → B → C

        ↑

      HEAD
```

---

## History Commands

View history:

```bash
git log
```

Compact view:

```bash
git log --oneline
```

Graph:

```bash
git log --graph --oneline --all
```

Inspect commit:

```bash
git show <hash>
```

Compare changes:

```bash
git diff

git diff --staged
```

Find line ownership:

```bash
git blame file.py
```

---

# Chapter 5 — Branches

A branch is **not a copy**.

It is simply a pointer to a commit.

Example:

```text
A → B → C

        ↑

      main
```

Create another branch:

```text
A → B → C

      ↑    ↑

   main feature/login
```

---

## Branch Workflow

```text
Create Branch

↓

Develop

↓

Commit

↓

Push

↓

Pull Request

↓

Merge

↓

Delete Branch
```

---

## Branch Naming

Examples:

```text
feature/auth

feature/mcp

bugfix/login

hotfix/security

docs/readme

refactor/database

chore/dependencies
```

---

## Branch Commands

```bash
git branch

git switch feature/login

git switch -c feature/login
```

---

# Chapter 6 — GitHub Flow

GitHub Flow is the collaboration model used by many modern software teams.

Workflow:

```text
Issue

↓

Branch

↓

Develop

↓

Commit

↓

Push

↓

Pull Request

↓

Code Review

↓

CI

↓

Merge

↓

Delete Branch
```

---

## GitHub Issues

Every task should begin with an Issue.

Examples:

```text
Add JWT Authentication

Improve README

Fix Login Timeout
```

---

## Pull Requests

A Pull Request is a request to review and merge your work.

Typical PR includes:

* Title
* Description
* Related Issue
* Changed files
* Review discussion
* CI results

---

## Code Review

Review for:

* correctness
* readability
* testing
* security
* documentation

---

# Chapter 7 — Conventional Commits & Semantic Versioning

Commit format:

```text
type(scope): description
```

Example:

```text
feat(auth): add JWT authentication
```

---

## Common Types

```text
feat

fix

docs

style

refactor

test

perf

build

ci

chore
```

---

## Examples

```text
feat(api): add OpenAI provider

fix(auth): validate token expiry

docs(readme): improve installation

refactor(database): simplify repository

test(api): add integration tests
```

---

## Breaking Changes

```text
feat(auth)!: replace username with email
```

or

```text
BREAKING CHANGE:
```

---

## Semantic Versioning

```
MAJOR.MINOR.PATCH
```

Example:

```
2.5.3
```

Rules:

PATCH

Bug fixes

```
1.0.0

↓

1.0.1
```

MINOR

New backward-compatible feature

```
1.0.0

↓

1.1.0
```

MAJOR

Breaking change

```
1.0.0

↓

2.0.0
```

---

# Chapter 8 — Releases & Tags

Commits are for developers.

Releases are for users.

---

## Git Tags

A tag marks a specific commit.

Example:

```text
A → B → C → D

      ↑

    v1.0.0
```

---

## Tag Types

Lightweight:

```bash
git tag v1.0.0
```

Annotated:

```bash
git tag -a v1.0.0 -m "Initial release"
```

---

## GitHub Releases

GitHub Releases provide:

* version
* release notes
* downloadable assets
* documentation

---

Release lifecycle:

```text
Development

↓

Testing

↓

Merge

↓

Tag

↓

GitHub Release

↓

Deployment
```

---

# Chapter 9 — Production Repository Structure

Every professional repository should eventually resemble:

```text
project/

├── .github/
│   ├── ISSUE_TEMPLATE/
│   ├── workflows/
│   ├── pull_request_template.md
│   └── CODEOWNERS
│
├── docs/
├── src/
├── tests/
│
├── .gitignore
├── README.md
├── LICENSE
├── CHANGELOG.md
├── CONTRIBUTING.md
├── CODE_OF_CONDUCT.md
├── pyproject.toml
└── requirements.txt
```

---

## README.md

Should include:

* Project Overview
* Features
* Installation
* Usage
* Architecture
* Roadmap
* Contributing
* License

---

## .gitignore

Ignore:

```text
__pycache__/

.env

venv/

dist/

build/

coverage/

.pytest_cache/

.vscode/

.idea/
```

Never commit secrets.

---

## LICENSE

Recommended starting point:

MIT License

---

## CHANGELOG.md

Document every release.

Example:

```text
Added

Fixed

Improved

Removed
```

---

## CONTRIBUTING.md

Describe:

* setup
* coding standards
* branching
* commit conventions
* testing
* pull requests

---

## CODE_OF_CONDUCT.md

Defines community expectations and reporting guidelines.

---

## .github/

Contains:

```text
Issue Templates

Pull Request Template

GitHub Actions

CODEOWNERS

Dependabot
```

---

## Branch Protection

Recommended rules:

* Require Pull Requests
* Require successful CI
* Require review approval
* Block force pushes
* Protect `main`

---

# Professional Workflow Summary

Every feature should follow this lifecycle:

```text
GitHub Issue
        │
        ▼
Feature Branch
        │
        ▼
Development
        │
        ▼
Conventional Commits
        │
        ▼
Push
        │
        ▼
Pull Request
        │
        ▼
Code Review
        │
        ▼
CI Checks
        │
        ▼
Merge
        │
        ▼
Delete Branch
        │
        ▼
Semantic Version
        │
        ▼
Git Tag
        │
        ▼
GitHub Release
```

---

# Repository Checklist

Every future repository should aim to include:

* README.md
* LICENSE
* CHANGELOG.md
* CONTRIBUTING.md
* CODE_OF_CONDUCT.md
* .gitignore
* .github/
* docs/
* src/
* tests/

---

# Engineering Principles Learned in Week 0

By completing this week, you have learned to:

* Understand Git internals rather than memorizing commands.
* Build clean, traceable commit history.
* Use branches safely.
* Collaborate through GitHub Flow.
* Write Conventional Commits.
* Apply Semantic Versioning.
* Publish releases with tags.
* Structure repositories for long-term maintainability.
* Treat Git as an engineering database, not just a backup tool.

---

# Final Outcome

At the end of Week 0, you are no longer simply using Git—you are following a professional engineering workflow.

This foundation will be reused across every repository in your AI Infrastructure Architect roadmap, including:

* ai-lab
* ai-tools
* ai-studio
* mcp-server
* rag-engine
* llm-platform
* gpu-cluster
* kubernetes-ai

From Week 1 onward, Git will become your default engineering workflow while you focus on Linux, infrastructure, networking, containers, Kubernetes, AI platforms, and production systems.
