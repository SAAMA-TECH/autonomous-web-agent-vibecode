# Architectural Blueprint: Autonomous Web Agent (AWA)

This document describes the architectural philosophy, execution pipelines, data lifecycle, optimization strategies, and future roadmap of the General Autonomous Web Agent.

---

## 🏛️ Architectural Philosophy

The design of the Autonomous Web Agent relies on three core tenets:

1. **Strict Stage Separation**: Each step in the processing pipeline is atomic and isolated. The planner does not access the browser; the browser does not call LLMs; the post-processor does not navigate.
2. **Schema-Driven State (Contracts)**: There is no implicit state. All stages pass data strictly via validated Pydantic models.
3. **Context Token Hygiene**: LLM operations are cost-bounded. The agent implements aggressive HTML cleanup, ad blocking, CSS strip-out, and Markdown minification to reduce token waste by up to 95%.

---

## 🗺️ Component Diagram

```mermaid
graph TD
    subgraph Client Layer
        FE[React Frontend]
    end

    subgraph Orchestration Layer (Member A)
        API[FastAPI Gateway]
        LLM[LLM Service Abstraction]
        Orch[State Machine Orchestrator]
    end

    subgraph Action Layer (Member B)
        PW[Playwright Driver]
        Tabs[Multi-Tab Manager]
    end

    subgraph Data & Extraction Layer (Member C)
        Clean[DOM Clean & AdBlock]
        MD[MarkItDown Parser]
        Verify[Verification Engine]
    end

    subgraph Shared Contract
        Schemas[Pydantic Frozen Schemas]
    end

    FE <-->|REST API JSON| API
    API <--> Orch
    Orch <--> LLM
    Orch -->|BrowserCommand| PW
    PW -->|Raw HTML & Screenshots| Tabs
    Tabs -->|Raw HTML| Clean
    Clean -->|Clean HTML| MD
    MD -->|Clean Markdown| Verify
    Verify -->|Confidence Report| Orch
```

---

## ⚡ The 5-Stage Pipeline

```
[Understand] ──> [Plan] ──> [Browse & Process] ──> [Verify] ──> [Deliver]
```

### Stage 1 — Understand
* **Inputs**: Raw unstructured user query, URL suggestions, constraints.
* **Process**: LLM parses the input, extracts the core objective, explicit constraints, and implicit goals.
* **Output**: `GoalSchema` (frozen Pydantic JSON).

### Stage 2 — Plan
* **Inputs**: `GoalSchema`.
* **Process**: Planner LLM evaluates the goals and builds a sequential list of steps.
* **Output**: `List[PlanStep]`.

### Stage 3 — Browse & Process
* **Inputs**: `List[PlanStep]`.
* **Process**: Playwright runs browser actions. Ad-blockers discard metrics and trackers. DOM is cleaned of `<style>`, `<script>`, SVG, and metadata. Markdown conversion renders text context.
* **Output**: `List[BrowserResult]`, `List[ProcessedPage]`.

### Stage 4 — Verify
* **Inputs**: `List[ProcessedPage]`.
* **Process**: Evaluates cross-source agreement. Checks assertions from Source A against assertions from Source B.
* **Output**: Confidence score calculated using:
  $$\text{confidence} = \frac{\text{agreeing\_sources}}{\text{total\_sources}}$$

### Stage 5 — Deliver
* **Inputs**: Final verified results and screenshots.
* **Process**: Synthesizes tabular comparison layouts, sources bibliography, and confidence badges.
* **Output**: `FinalReport` (structured JSON + Markdown UI format).
