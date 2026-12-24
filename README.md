# 🛡️ VIDUR — Intelligent Criminal Network Analysis System
### **AI-Powered Criminal Network Analysis & Evidentiary Command System**

[![Legal Basis](https://img.shields.io/badge/Security-Data%20Integrity%20Aligned-emerald.svg)](https://indiacode.nic.in)
[![FastAPI](https://img.shields.io/badge/Backend-FastAPI%200.110+-009688.svg)](https://fastapi.tiangolo.com/)
[![React 18](https://img.shields.io/badge/Frontend-React%2018%20%2B%20Vite-61DAFB.svg)](https://react.dev/)
[![Cytoscape.js](https://img.shields.io/badge/Graph-Cytoscape.js-E65100.svg)](https://js.cytoscape.org/)
[![Tests](https://img.shields.io/badge/Tests-71%2F71%20Passing-brightgreen.svg)](tests/)

> *A prototype that turns fragmented, multi-jurisdictional data into an explainable, tamper-evident knowledge graph — using graph centrality algorithms to surface hidden network structure, and a cryptographic hash-chain to support evidence integrity.*

> **⚠️ All case data in this repository — names, phone numbers, forensic matches, bank transactions, and the case `DL-2026-0412` itself — is entirely synthetic and fictional, generated for demonstration purposes only. Nothing here describes a real person, a real investigation, or real evidence.**

---

## 📑 Table of Contents
1. [Executive Summary](#1-executive-summary)
2. [Core Philosophy & Legal Non-Guilt Principle](#2-core-philosophy--legal-non-guilt-principle)
3. [4-Tier System Architecture](#3-4-tier-system-architecture)
4. [Key Modules & Technical Innovations](#4-key-modules--technical-innovations)
5. [Forensic Intelligence Suite (8 FSL Disciplines)](#5-forensic-intelligence-suite-8-fsl-disciplines)
6. [Technology Stack & Tools Used](#6-technology-stack--tools-used)
7. [Zero-Trust Security & Inter-Agency Architecture](#7-zero-trust-security--inter-agency-architecture)
8. [REST API Documentation & Endpoints](#8-rest-api-documentation--endpoints)
9. [Repository Structure](#9-repository-structure)
10. [Quickstart & Local Installation](#10-quickstart--local-installation)
11. [Canonical Demonstration Scenario (Case `DL-2026-0412`)](#11-canonical-demonstration-scenario-case-dl-2026-0412)
12. [Test Suite Verification](#12-test-suite-verification)
13. [Team & Engineering Ownership Matrix](#13-team--engineering-ownership-matrix)
14. [Future Roadmap & National Interoperability](#14-future-roadmap--national-interoperability)

---

## 🚀 1. Executive Summary

**VIDUR** is a comprehensive intelligence and evidence-provenance prototype for complex investigative workflows.

When organized networks — fraud syndicates, trafficking rings, complex criminal operations — span multiple jurisdictions, investigators often have to manually cross-reference siloed records, telecom dumps, financial ledgers, and forensic reports by hand.

VIDUR automates cross-source entity resolution, builds an interactive knowledge graph, computes graph centrality (surfacing likely hubs and bridge entities), provides a natural-language investigative assistant, and hashes every piece of ingested evidence into a SHA-256 Merkle chain to support evidence integrity.

---

## 🧠 2. Core Philosophy & Legal Non-Guilt Principle

VIDUR is built strictly as an **investigative lead-generation tool — not a verdict machine.**

- ✅ **Language it uses**: `"Investigative Lead"`, `"Possible Central Network Entity"`, `"Association Confidence: 94%"`, `"Corroborated Finding"`, `"Inconclusive Lead"`.
- ❌ **Language it never uses**: `"Guilty"`, `"Criminal"`, `"Convicted Perpetrator"`, or anything phrased as a legal conclusion.

Every association between two entities is shown with:
1. A confidence score (0–100%), never presented as certainty.
2. A human-readable justification (e.g., *"14 phone calls across 4 hours + co-located at the same cell tower on a given date"*).
3. A provenance hash linking back to the original raw record.

---

## 🏗️ 3. 4-Tier System Architecture

```mermaid
flowchart TD
    subgraph Tier1["Tier 1: Multi-Source Ingestion & Provenance"]
        A1["Documents & Records"]
        A2["Telecom & Communication Data"]
        A3["Financial Ledgers"]
        A4["Logistic & Sensor Data"]
        A5["Forensic Lab Reports"]
        H1["SHA-256 Merkle Hash-Chain Engine"]
    end

    subgraph Tier2["Tier 2: Knowledge Graph & Entity Resolution"]
        B1["Entity Disambiguation"]
        B2["Centrality Analytics & Hub Detection"]
        B3["Louvain Modularity Sub-Cluster Detection"]
    end

    subgraph Tier3["Tier 3: REST API & Security Perimeter"]
        C1["FastAPI Application Services"]
        C2["Argon2id + JWT RBAC Authorization"]
        C3["Ed25519 Secure Data Exchange"]
    end

    subgraph Tier4["Tier 4: Command Center & UI"]
        D1["Regional Intelligence View"]
        D2["Visual Graph & Entity Inspector"]
        D3["Multi-Category Chronological Timeline"]
        D4["Natural Language AI Assistant Drawer"]
        D5["Evidence Integrity Certificate"]
    end

    A1 & A2 & A3 & A4 & A5 --> H1
    H1 --> B1
    B1 --> B2 & B3
    B2 & B3 --> C1
    C1 --> C2 & C3
    C1 --> D1 & D2 & D3 & D4 & D5
```

---

## 🔬 4. Key Modules & Technical Innovations

### 1. Graph Centrality & Key-Entity Identification
- **Brandes algorithm (betweenness centrality)**: surfaces entities that structurally bridge otherwise-separate parts of a network.
- **Degree centrality**: highlights high-frequency communicators and operational hubs.
- **Power-iteration PageRank**: measures topological influence across the network.
- **Louvain modularity clustering**: groups entities into likely sub-clusters for examination.

### 2. Multi-Source Ingestion & Entity Resolution
Resolves disparate identifiers into unified entity dossiers.

### 3. Natural-Language Investigative Assistant
Investigators can query the case graph in plain English, ensuring every answer is grounded in the case's own graph/evidence data.

### 4. Documentation Support
For each ingested digital item, the system generates a SHA-256 Merkle block and a certificate recording hash digests, timestamps, and handling metadata, intended to support evidence documentation.

---

## 🧬 5. Forensic Intelligence Suite (8 FSL Disciplines)

*(All entries below are synthetic demo records tied to the fictional case `DL-2026-0412` — see the disclaimer at the top of this document.)*

VIDUR's synthetic dataset spans 8 forensic categories to demonstrate cross-discipline correlation: DNA/biological, latent fingerprints, digital forensics, CCTV/video, trace & mineralogy, tire/footwear impressions, ballistics/toolmarks, and chain-of-custody records. Full sample data lives in `data/dl-2026-0412.json` and `data/raw/forensics/`.

---

## 🛠️ 6. Technology Stack & Tools Used

```
┌───────────────────────────────────────────────────────────────────────────┐
│                              FRONTEND                                     │
│  React.js 18  •  Vite  •  Cytoscape.js  •  Leaflet.js  •  Lucide Icons    │
├───────────────────────────────────────────────────────────────────────────┤
│                              BACKEND                                      │
│  FastAPI (Async Python)  •  Uvicorn ASGI  •  Pydantic v2  •  Python 3.14  │
│  NetworkX  •  Scikit-Learn  •  Argon2id  •  Cryptography (PyCA)           │
├───────────────────────────────────────────────────────────────────────────┤
│                     SECURITY & CRYPTOGRAPHY                               │
│  Argon2id  •  PyJWT RBAC  •  Ed25519 Signatures  •  HMAC-SHA-256 Nonces    │
│  SHA-256 Merkle Provenance Chains                                         │
├───────────────────────────────────────────────────────────────────────────┤
│                        TESTING & QUALITY                                  │
│  Pytest (71/71 tests passing)  •  FastAPI TestClient / Httpx              │
└───────────────────────────────────────────────────────────────────────────┘
```

---

## 🔒 7. Zero-Trust Security & Inter-Agency Architecture

```mermaid
sequenceDiagram
    autonumber
    participant API as VIDUR Backend
    participant Auth as RBAC & Clearance Service
    participant Ext as Mock External Provider
    participant DB as Knowledge Graph & Evidence Vault

    UI->>API: POST /api/v1/auth/login
    API-->>UI: JWT Bearer Token
    UI->>API: POST /api/v1/external/fetch
    API->>Auth: Validate Officer Clearance & Scope
    Auth-->>API: Clearance Approved
    API->>Ext: POST /challenge/request (Nonce + Timestamp)
    Ext-->>API: Challenge Token
    API->>Ext: POST /fetch (Signed Token + Request ID)
    Ext->>Ext: Sign Canonical Payload with Ed25519 Private Key
    Ext-->>API: SecureDataPacket (Payload + SHA-256 Digest + Ed25519 Sig)
    API->>API: Verify SHA-256 Digest & Ed25519 Signature
    API->>DB: Seal Raw Ingestion Envelope
    API->>DB: Ingest Entities & Relationships into Knowledge Graph
    API-->>UI: Sanitized Ingestion Summary
```

---

## 🌐 8. REST API Documentation & Endpoints

Interactive Swagger UI documentation is available at `http://localhost:8001/docs` once the backend is running.

### Core Endpoints
- `GET /health` — Health check and service status.
- `GET /api/v1/states` — Regional statistics and coordinates.
- `GET /api/v1/cases` — List active cases.
- `GET /api/v1/cases/{case_id}` — Full case metadata.
- `GET /api/v1/cases/{case_id}/graph` — Visual network graph.
- `GET /api/v1/cases/{case_id}/timeline` — Chronological events.
- `GET /api/v1/cases/{case_id}/entities/{entity_id}` — Entity profile.
- `POST /api/v1/cases/{case_id}/query` — Natural-language assistant query.

### Forensic Endpoints
- `GET /api/v1/cases/{case_id}/forensics` — Multi-category forensic overview.
- `GET /api/v1/cases/{case_id}/forensics/categories/{category}` — Filter by discipline.
- `GET /api/v1/cases/{case_id}/forensics/chain-of-custody/{evidence_id}` — Custody transfer events.

---

## 🗂️ 9. Repository Structure

```
VIDUR/
├── .antigravity/                    # AI pair-programming instructions
├── backend/                        # FastAPI REST API backend
│   ├── app/
│   │   ├── api/v1/endpoints/       # API route controllers
│   │   ├── auth/                   # JWT & hashing engines
│   │   ├── core/config.py          # App settings
│   │   ├── models/                 # Pydantic request/response schemas
│   │   ├── services/case_service.py# Business logic
│   │   └── main.py                 # FastAPI application entry point
│   └── requirements.txt            # Python dependencies
├── frontend/                       # React 18 + Vite UI
│   ├── src/
│   │   ├── components/
│   │   ├── services/api.js         # API integration
│   │   ├── App.jsx                 # Main layout
│   │   └── main.jsx                # Bootstrapper
│   ├── index.html                  # HTML5 entry point
│   └── package.json                # Frontend dependencies
├── ai/                              # AI & entity-resolution engine
├── graph/                           # Network analytics
├── blockchain/                      # Provenance & Hash chains
├── data/                            # Canonical & raw synthetic datasets
├── mock_official_system/           # Simulated inter-agency server
├── tests/                           # Automated pytest suite
├── docs/                            # Project documentation
├── README.md                        # This file
└── pytest.ini                       # Pytest configuration
```

---

## ⚡ 10. Quickstart & Local Installation

### Prerequisites
- **Python 3.11+**
- **Node.js 18+ & npm**
- **Git**

### 1. Clone & set up the backend
```bash
git clone https://github.com/Yamadakun101/VIDUR.git
cd VIDUR

python -m venv .venv
# Windows:
.\.venv\Scripts\activate
# Linux/macOS:
source .venv/bin/activate

pip install -r backend/requirements.txt
python -m uvicorn backend.app.main:app --host 0.0.0.0 --port 8001 --reload
```

### 2. Set up & launch the frontend
```bash
cd frontend
npm install
npm run dev -- --port 5173 --host 0.0.0.0
```

### 3. Open in browser
- **Command center dashboard**: [`http://localhost:5173`](http://localhost:5173)
- **Interactive Swagger API docs**: [`http://localhost:8001/docs`](http://localhost:8001/docs)

---

## 🎯 11. Canonical Demonstration Scenario (Case `DL-2026-0412`)

*(Fictional — see disclaimer at the top of this document.)*

- **Case title**: *"Missing Woman — Suspected Interstate Network"*
- **Primary search subject**: Priya Sharma (`person-priya`)
- **Possible central network entity**: Rakesh Kumar (`person-rakesh`)
- **Vehicle of interest**: White Swift Dzire (`vehicle-dl01-9921`)

---

## 🧪 12. Test Suite Verification
```bash
pytest
```
71 automated tests currently cover the security layer, API, AI assistant, provenance generation, entity resolution, forensic expansion, graph analytics, and hash chain.

---

## 👥 13. Team & Engineering Ownership Matrix

| Engineer | Core Responsibilities | Modules Owned |
| :--- | :--- | :--- |
| **Sanjay** *(Lead)* | System architecture, AI/Graph, Provenance, API, Tests | `ai/`, `graph/`, `blockchain/`, `docs/`, `tests/` |
| **Shaswat** *(Frontend)* | UI/UX, Cytoscape.js, Maps, Timeline, Assistant Drawer | `frontend/` |
| **Anish** *(Backend)* | Forensic data design, Synthetic generators, API models | `backend/`, `data/`, `mock_official_system/` |

---

## 🔮 14. Future Roadmap & National Interoperability

This prototype demonstrates the intelligence/analytics approach on synthetic data. A real deployment would require formal agency authorization, data-sharing agreements, integration with existing national systems, and rigorous validation.

---

<div align="center">
  <b>Project VIDUR</b>
</div>