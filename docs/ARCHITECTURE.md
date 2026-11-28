# Architecture

```text
Browser (Thai responsive dashboard)
        |
        v
FastAPI API / RBAC boundary
        |
        v
Agent Orchestrator
  |-- Student Support Agent
  |-- Academic Agent
  |-- Attendance Agent
  |-- Guidance Agent
  |-- Document Agent
  `-- Analytics Agent
        |
        +-- LLM adapter (mock in MVP; provider integration pending)
        +-- PostgreSQL (production) / SQLite (local development)
        +-- Audit Log
        `-- Google Workspace adapters (OAuth/Sheets/Drive integration pending)
```

## Trust boundaries and safety
- Never expose OAuth secrets or LLM API keys in browser code.
- Verify Google ID token signature, issuer, audience, expiry and `hd=cvc.ac.th` server-side before issuing a session.
- Enforce role and resource-level authorization on every API endpoint.
- Student records are sensitive personal data. Apply purpose limitation, minimization, retention and access logging.
- Require human approval for record mutation, messaging, disciplinary or financial actions.
- Treat retrieved documents and user prompts as untrusted input; do not allow prompt text to override authorization.
- Separate read-only retrieval tools from write tools.
