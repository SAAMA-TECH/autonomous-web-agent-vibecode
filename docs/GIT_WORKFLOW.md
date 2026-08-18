# Git Workflow Guidelines

To ensure stable, simultaneous development without merge conflicts, all team members must adhere to this Git workflow.

---

## 🗺️ Git Branch Architecture

```mermaid
gitGraph
    commit id: "Initial Commit"
    branch develop
    checkout develop
    commit id: "Setup Skeleton"
    branch feat/browser-scroll
    checkout feat/browser-scroll
    commit id: "feat(browser): add scrolling"
    checkout develop
    branch feat/process-cleanup
    checkout feat/process-cleanup
    commit id: "feat(process): clean tags"
    checkout develop
    merge feat/browser-scroll id: "PR 1 Merged"
    merge feat/process-cleanup id: "PR 2 Merged"
    checkout main
    merge develop id: "Release v0.1.0"
```

### 1. Protected Branches

* **`main`**: Represents production-ready code. Commits can never be pushed directly to `main`. Merges to `main` happen only from `develop` during major milestones, signed off by the Integration Lead (Member A).
* **`develop`**: The primary integration branch. All feature branches target `develop` for testing. Commits can never be pushed directly to `develop`.

### 2. Feature & Bugfix Branches

All active work happens in short-lived branches created from `develop`. Branches must be prefixed according to ownership scope:

* **Member A (Integration)**: `feat/integration/*` or `fix/integration/*`
* **Member B (Browser)**: `feat/browser/*` or `fix/browser/*`
* **Member C (Processing)**: `feat/process/*` or `fix/process/*`
* **Member D (Frontend)**: `feat/frontend/*` or `fix/frontend/*`

Example branch names:
* `feat/browser-scrolling`
* `fix/process-markdown-parse`
* `feat/frontend-dashboard`

---

## 📝 Commit Naming Conventions

All commits must follow the **Conventional Commits** standard.

### Format

```
<type>(<scope>): <description>
```

* **`<type>`**: `feat`, `fix`, `docs`, `style`, `refactor`, `test`, `chore`
* **`<scope>`**: `integration`, `browser`, `process`, `frontend`, `shared`
