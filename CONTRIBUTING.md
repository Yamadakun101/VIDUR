# Contributing to VIDUR

Thanks for your interest in VIDUR — an Autonomous Multi-Jurisdictional Intelligence & Cryptographic Provenance Suite.

This repository is a **prototype** demonstrating a 4-tier intelligence pipeline built on synthetic data. Contributions, bug reports, and architectural suggestions are welcome.

---

## Development Setup

### Prerequisites
- Python 3.11+
- Node.js 18+ and npm
- Git

### Backend

```bash
python -m venv .venv
source .venv/bin/activate        # Linux/macOS
# .\.venv\Scripts\activate       # Windows PowerShell

pip install -r backend/requirements.txt
python -m uvicorn backend.app.main:app --host 0.0.0.0 --port 8001 --reload
```

### Frontend

```bash
cd frontend
npm install
npm run dev -- --port 5173 --host 0.0.0.0
```

---

## Running Tests

```bash
pytest
```

All 71 tests must pass before a change is considered complete. The suite covers the security layer, REST API, AI assistant grounding, provenance hash-chain generation, entity resolution, forensic expansion, and graph analytics.

---

## Code Standards

- **Python**: Follow PEP 8. Keep functions small and typed where practical. Pydantic v2 for all API contracts.
- **JavaScript / React**: Functional components with hooks. Colocate state in the nearest common parent.
- **No hardcoded secrets**: Use `.env` (see `.env.example`). Never commit credentials.
- **Synthetic data only**: Every record in `data/` and the demo cases must remain fictional. Do not add real personal data.
- **Legal non-guilt language**: Never introduce automated verdict language (`"guilty"`, `"criminal perpetrator"`). VIDUR generates **investigative leads**, not verdicts. Use calibrated confidence and explainable justifications.

---

## Commit Conventions

We use conventional commit prefixes:

| Prefix | Use |
| :--- | :--- |
| `feat:` | A new feature or module |
| `fix:` | A bug fix |
| `docs:` | Documentation only |
| `chore:` | Tooling, refactors, housekeeping |
| `test:` | Adding or correcting tests |

Keep the first line under 72 characters. Describe *why* in the body when non-obvious.

---

## Pull Requests

1. Branch from `main`: `git checkout -b feat/your-feature`.
2. Run `pytest` locally — all tests must pass.
3. Keep the change focused. One logical change per PR.
4. Update `CHANGELOG.md` under the `Unreleased` section if the change is user-visible.
5. Open the PR with a clear summary and verification steps.

---

## Reporting Security Issues

Please do **not** open a public issue for security vulnerabilities. Contact the maintainers directly and allow time for a fix before disclosure.

---

<div align="center">
  <b>Project VIDUR • Built for clarity, provenance, and investigative acceleration</b>
</div>
