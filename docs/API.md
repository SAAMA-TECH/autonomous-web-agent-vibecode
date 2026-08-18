# API Documentation: Autonomous Web Agent

This API manages the execution lifecycles of the Autonomous Web Agent. It is built using FastAPI and communicates via JSON.

---

## ⚡ Summary of Endpoints

| Endpoint | Method | Owner | Description |
| :--- | :--- | :--- | :--- |
| [`/plan`](#post-plan) | `POST` | Member A | Accepts a user request and compiles it into an ordered execution plan. |
| [`/browse`](#post-browse) | `POST` | Member B | Executes navigation, clicks, and scrolls using Playwright. |
| [`/process`](#post-process) | `POST` | Member C | Cleans DOM, strips boilerplate, converts to Markdown, and extracts entities. |
| [`/verify`](#post-verify) | `POST` | Member C | Compares assertions across sources, calculates confidence scores. |
| [`/health`](#get-health) | `GET` | Member A | Evaluates system status, Playwright installation, and API connectivity. |
