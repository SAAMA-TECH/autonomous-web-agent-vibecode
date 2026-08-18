# Coding & Development Standards

This document establishes the code quality, formatting, error-handling, and logging standards for the Autonomous Web Agent repository.

---

## ⚡ Linting, Formatting, & Styling

To maintain readability and clean diffs, this repository uses **Ruff** for all linting and code formatting, superseding Black, Flake8, and isort.

* **Formatter Rules**: Line length is capped at **100 characters**. Imports must be sorted alphabetically, grouped by standard library, third-party, and internal modules.
* **Command Check**:
  ```bash
  ruff check . --config configs/ruff.toml
  ruff format --check . --config configs/ruff.toml
  ```

---

## 🏷️ Type Hints

Type definitions are mandatory for all backend and frontend files.

* **Backend (Python)**: Every function declaration must have explicit parameters and return type annotations.
  * Avoid `Any` type. If a field can be null, wrap it explicitly in `Optional[...]`.
* **Frontend (TypeScript)**: Do not use `any`. Define interfaces for all API response payloads and component props.

---

## 📂 Naming Conventions

* **Directories & Packages**: All folder names must be lowercase `snake_case` (e.g., `backend/processing/`, `tests/unit/`).
* **Python Files**: All file names must be lowercase `snake_case` (e.g., `ad_blocker.py`, `schemas.py`).
* **Python Classes**: Must use `PascalCase` (e.g., `BrowserExecutor`, `VerificationEngine`).
* **Python Functions & Variables**: Must use lowercase `snake_case` (e.g., `clean_dom()`, `page_source`).

---

## 🚨 Error Handling Policy

1. **Custom Exceptions**: Define specific domain exceptions extending a base exception `ProcessingError` or `AWAException`.
2. **No Bare Excepts**: Banish `except: pass` and generic `except Exception:` blocks unless logging the traceback at top orchestrator loop level.
3. **Graceful Failures**: If a step fails, return schema conformant payloads with populated error message fields.

---

## 📜 Logging Standard

We forbid the use of `print()` statements in backend execution code. Instead, we use Python's built-in `logging` module.

```python
import logging
logger = logging.getLogger(__name__)
```
