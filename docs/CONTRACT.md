# Team Engineering Contract: General Autonomous Web Agent

This contract is a formal agreement between the four engineering members of this hackathon project. It enforces development isolation, schema-based communication, and rigorous quality standards to prevent merge conflicts and enable simultaneous independent progress.

---

## 👥 Ownership & Boundaries

```mermaid
classDiagram
    class MemberA_IntegrationLead {
        +Folder: backend/integration/
        +Folder: shared/ (Authoritative)
        +FastAPI Endpoints
        +LLM Abstraction
        +Database Cache
        +Main orchestration
    }
    class MemberB_BrowserSpecialist {
        +Folder: backend/browser/
        +Playwright setup
        +Tab control
        +Scrolling & Clicking
        +DOM capture
    }
    class MemberC_ProcessingSpecialist {
        +Folder: backend/processing/
        +Ad blocking
        +DOM cleaning
        +MarkItDown conversion
        +Entity extraction
        +Verification & Confidence
    }
    class MemberD_FrontendDeveloper {
        +Folder: frontend/
        +React Application
        +TypeScript setup
        +Execution dashboard
        +Report visualizations
    }
    MemberA_IntegrationLead --> MemberB_BrowserSpecialist : Orchestrates via Schemas
    MemberA_IntegrationLead --> MemberC_ProcessingSpecialist : Process / Verify calls
    MemberD_FrontendDeveloper --> MemberA_IntegrationLead : Queries REST API
```

| Member | Directory Scope | Forbidden Directories | Key Inputs / Expected Outputs |
| :--- | :--- | :--- | :--- |
| **Member A**<br>*(Integration)* | `backend/integration/`<br>`shared/`<br>`configs/`<br>`scripts/` | `backend/browser/`<br>`backend/processing/`<br>`frontend/` | **Inputs**: Frontend requests<br>**Outputs**: Main FastAPI runner, LLM clients, state-machine loop, system SQLite cache |
| **Member B**<br>*(Browser)* | `backend/browser/` | `backend/integration/`<br>`backend/processing/`<br>`frontend/`<br>`shared/` | **Inputs**: `BrowserCommand` step list<br>**Outputs**: `BrowserResult` containing raw HTML, screenshot paths, status codes |
| **Member C**<br>*(Processing)* | `backend/processing/` | `backend/integration/`<br>`backend/browser/`<br>`frontend/`<br>`shared/` | **Inputs**: Raw HTML payload, schema properties<br>**Outputs**: `ProcessedPage` (Markdown, entities) and `VerificationReport` |
| **Member D**<br>*(Frontend)* | `frontend/` | `backend/` (all)<br>`shared/` | **Inputs**: API endpoints (`/plan`, `/browse`, `/process`, `/verify`)<br>**Outputs**: Interactive UI, task progress timeline, comparison tables, confidence badges |
