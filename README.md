# 🤖 General Autonomous Web Agent (AWA)

[![CI Pipeline](https://github.com/RehanShaikh-ai/autonomous-web-agent-vibecode/actions/workflows/ci.yml/badge.svg)](https://github.com/RehanShaikh-ai/autonomous-web-agent-vibecode/actions/workflows/ci.yml)
[![Python 3.11](https://img.shields.io/badge/python-3.11-blue.svg)](https://www.python.org/downloads/release/python-3110/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

An enterprise-grade, resilient **General Autonomous Web Agent** built to decompose user queries, plan multi-step web navigation, execute DOM actions via Playwright, sanitize contexts using MarkItDown, verify multi-source assertions, and present verified data in an interactive dashboard.

---

## 🏛️ System Architecture

The project is architected across 4 distinct specialist domains:

1. **Member A (Integration Lead)**: `backend/integration/` (FastAPI router, Orchestrator state machine, LLM service, SQLite session cache).
2. **Member B (Browser Specialist)**: `backend/browser/` (Playwright automation, multi-tab driver, click/scroll execution).
3. **Member C (Processing & Verification Specialist)**: `backend/processing/` (DOM cleaner, AdBlocker, MarkItDown adapter, Entity extractor, Verification engine).
4. **Member D (Frontend Developer)**: `frontend/` (React, TypeScript interactive execution timeline & report viewer).
