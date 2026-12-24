# 🛡️ VIDUR: Autonomous Multi-Jurisdictional Intelligence & Cryptographic Provenance Suite

**[BLOCKCHAIN · AI/ML · Autonomous AI Assistant · Zero-Trust Cryptographic Provenance · Distributed Knowledge Graph]**

[![AI / ML Pipeline](https://img.shields.io/badge/AI%2FML-Autonomous%20Reasoning%20%2B%20NLP-blueviolet?style=flat-square&logo=openai)](https://github.com/Yamadakun101/VIDUR)
[![Blockchain Provenance](https://img.shields.io/badge/Ledger-SHA--256%20Merkle%20Provenance-informational?style=flat-square&logo=blockchain)](https://github.com/Yamadakun101/VIDUR)
[![Backend: FastAPI](https://img.shields.io/badge/Backend-FastAPI%20Async-009688?style=flat-square&logo=fastapi)](https://fastapi.tiangolo.com/)
[![Frontend: React 18](https://img.shields.io/badge/Frontend-React%2018%20%2B%20Vite-61DAFB?style=flat-square&logo=react)](https://react.dev/)
[![Graph Analytics](https://img.shields.io/badge/Graph-Cytoscape.js%20%2B%20NetworkX-E65100?style=flat-square&logo=neo4j)](https://js.cytoscape.org/)
[![Security](https://img.shields.io/badge/Security-Argon2id%20+%20Ed25519-critical?style=flat-square&logo=letsencrypt)](https://github.com/Yamadakun101/VIDUR)
[![Tests](https://img.shields.io/badge/Tests-71%2F71%20Passing-brightgreen?style=flat-square&logo=pytest)](tests/)

---

> **"Turning fragmented, multi-jurisdictional data into an explainable, tamper-evident intelligence graph through autonomous AI reasoning and cryptographic provenance."**

> **⚠️ DISCLAIMER & DATA NOTICE**: All cases, entities, phone numbers, financial ledgers, forensic lab reports, and operational records contained within this repository (including canonical demonstration case `DL-2026-0412`) are **entirely synthetic and fictional**. They are generated strictly for technical evaluation, demonstration, and architectural benchmarking. Nothing herein describes real persons, active investigations, or actual evidentiary material.

---

## ⚡ Executive Summary: The VIDUR Paradigm

Traditional criminal and intelligence investigations are crippled by **siloed databases, manual CDR/ANPR correlation, delayed forensic coordination, and vulnerable paper-trail custody**. When sophisticated syndicates operate across state and national borders, investigators spend weeks manually stitching together phone call dumps, financial ledger lines, and disparate police reports — often missing vital bridge entities in the noise.

**VIDUR** solves this by fusing **Distributed Knowledge Graphs, Autonomous AI Reasoning, and Zero-Trust Cryptographic Provenance** into a unified, high-performance command center.

### Why VIDUR Outperforms the Traditional Route:
| Metric / Dimension | Traditional Manual Investigation | The VIDUR Platform |
| :--- | :--- | :--- |
| **Data Ingestion Speed** | Weeks (Manual data entry across spreadsheets) | **Real-Time** (< 200ms per multi-source batch ingestion) |
| **Cross-Source Correlation** | Manual ocular inspection & guesswork | **Automated Entity Resolution** (Fuzzy matching + Graph clustering) |
| **Network Discovery** | Subjective instinct; easy to miss bridge entities | **Algorithmic Graph Centrality** (Brandes Betweenness & Louvain Modularity) |
| **Investigative Querying** | Hours spent searching manual case files | **Autonomous AI Assistant** (Instant case-aware RAG querying) |
| **Evidence Admissibility** | Vulnerable to tampering, silent edits, or loss of custody | **Zero-Trust SHA-256 Merkle Provenance** (Tamper-evident hash chains) |

---

## 🏗️ System Architecture & 4-Tier Intelligence Pipeline

```mermaid
flowchart TD
    subgraph Tier1["Tier 1: Multi-Source Ingestion & Cryptographic Provenance"]
        A1["Structured DB Records"]
        A2["Telecom CDR & IP Logs"]
        A3["Financial Ledgers & UPI"]
        A4["Forensic Lab Reports (8 FSL)"]
        H1["SHA-256 Merkle Hash-Chain Engine"]
    end

    subgraph Tier2["Tier 2: Knowledge Graph & Entity Resolution"]
        B1["Entity Disambiguation & NER"]
        B2["Brandes Betweenness Centrality"]
        B3["Louvain Modularity Sub-Cluster Detection"]
    end

    subgraph Tier3["Tier 3: REST API & Security Perimeter"]
        C1["FastAPI Asynchronous Core"]
        C2["Argon2id + JWT RBAC Authorization"]
        C3["Ed25519 Inter-Agency Secure Exchange"]
    end

    subgraph Tier4["Tier 4: Command Center UI & AI Assistant"]
        D1["Interactive Network Visualizer (Cytoscape)"]
        D2["Multi-Category Chronological Timeline"]
        D3["Autonomous RAG AI Assistant Drawer"]
        D4["Tamper-Evident Evidence Seal"]
    end

    A1 & A2 & A3 & A4 --> H1
    H1 --> B1
    B1 --> B2 & B3
    B2 & B3 --> C1
    C1 --> C2 & C3
    C1 --> D1 & D2 & D3 & D4
```

---

## 🧠 Core Philosophy: The Legal Non-Guilt Principle

VIDUR is engineered from the ground up as an **investigative lead-generation accelerator — never a verdict machine.**

- ✅ **Accepted terminology**: `"Investigative Lead"`, `"Possible Central Network Entity"`, `"Association Confidence: 94%"`, `"Corroborated Finding"`, `"Topological Bridge"`.
- ❌ **Strictly prohibited terminology**: `"Guilty"`, `"Criminal Perpetrator"`, `"Convicted Mastermind"`, or any automated legal conclusion.

Every relationship surfaced by the graph carries:
1. **Calibrated Confidence Score** (0%–100%) reflecting multi-source corroboration.
2. **Explainable Justification Trail** (e.g., *"14 telecom handshakes across 4 hours + co-located cell tower activity"*).
3. **Cryptographic Provenance Pointer** linking back to the immutable raw data envelope.

---

## 🚀 Key Modules & Technical Innovations

### 1. Distributed Knowledge Graph & Graph Analytics (`graph/`)
Instead of treating data as flat tables, VIDUR maps every person, phone number, vehicle, bank account, location, and piece of evidence into a directed property graph:
- **Brandes Betweenness Centrality**: Instantly exposes high-leverage "broker" nodes that control information flow between distinct criminal sub-clusters.
- **Power-Iteration PageRank**: Ranks entities by structural influence across the entire intelligence graph.
- **Louvain Modularity Clustering**: Automatically partitions chaotic datasets into discrete operational cells.

### 2. Autonomous AI Investigative Assistant (`ai/`)
Investigators can query active cases in natural language (e.g., *"Show me all financial transactions connecting Rakesh Kumar to the stolen vehicle within 48 hours of the incident"*). The assistant operates via a **case-aware RAG architecture**, fetching live graph sub-structures and citing exact evidence IDs.

### 3. Zero-Trust Cryptographic Provenance Engine (`blockchain/`)
Every ingested document, intercepted call record, or forensic report is hashed through a **SHA-256 Merkle chain**. Any retroactive modification to the underlying database breaks the cryptographic hash pointer, instantly flagging evidence tampering and ensuring absolute chain-of-custody integrity.

### 4. Comprehensive Forensic Intelligence Suite (`data/`)
Simulates 8 distinct Forensic Science Laboratory (FSL) disciplines fully integrated into the graph:
1. DNA & Biological Profiling
2. Latent Fingerprint Analysis
3. Cyber & Digital Forensics (IP/MAC/Hash dumps)
4. CCTV & Biometric Facial Recognition
5. Trace & Chemical Mineralogy
6. Tire & Footwear Impression Analysis
7. Ballistics & Toolmark Matching
8. Tamper-Proof Chain-of-Custody Logging

---

## 🔒 Security & Inter-Agency Cryptographic Perimeter

```mermaid
sequenceDiagram
    autonumber
    participant UI as Command Center UI
    participant API as VIDUR FastAPI Gateway
    participant Auth as RBAC & Clearance Service
    participant Vault as Immutable Evidence Vault

    UI->>API: POST /api/v1/auth/login (Argon2id Verified)
    API-->>UI: JWT Bearer Token (Secure Claims)
    UI->>API: GET /api/v1/cases/{id}/graph (Bearer Token)
    API->>Auth: Validate Officer Clearance Level
    Auth-->>API: Clearance Granted
    API->>Vault: Fetch Graph Sub-Structure & Provenance Seals
    Vault-->>API: Encrypted Intelligence Packet + Ed25519 Signature
    API-->>UI: Sanitized, Graph-Ready JSON Payload
```

---

## 🌐 REST API Endpoints Reference

Interactive Swagger documentation is available at `http://localhost:8001/docs` upon launching the backend.

| Endpoint | Method | Description |
| :--- | :--- | :--- |
| `/health` | `GET` | System health, uptime, and database status check |
| `/api/v1/cases` | `GET` | List all active intelligence cases |
| `/api/v1/cases/{case_id}` | `GET` | Full metadata and dossier for a specific case |
| `/api/v1/cases/{case_id}/graph` | `GET` | Cytoscape-formatted nodes and edges for graph rendering |
| `/api/v1/cases/{case_id}/timeline` | `GET` | Multi-category chronological event stream |
| `/api/v1/cases/{case_id}/entities/{entity_id}` | `GET` | Unified entity profile and cross-source associations |
| `/api/v1/cases/{case_id}/query` | `POST` | Natural-language AI assistant query endpoint |
| `/api/v1/cases/{case_id}/forensics` | `GET` | FSL intelligence reports across 8 scientific disciplines |

---

## 🗂️ Repository Structure

```
VIDUR/
├── backend/                        # FastAPI REST API Backend
│   ├── app/
│   │   ├── api/v1/endpoints/       # Route controllers (Cases, Graph, AI, Forensics)
│   │   ├── auth/                   # JWT & Argon2id security services
│   │   ├── models/                 # Pydantic v2 data contracts
│   │   ├── services/               # Core business & graph logic
│   │   └── main.py                 # FastAPI application bootstrapper
│   └── requirements.txt            # Python dependencies
├── frontend/                       # React 18 + Vite Command Center UI
│   ├── src/
│   │   ├── components/             # Graph viewer, timeline, AI assistant, modals
│   │   ├── services/api.js         # REST API client integration
│   │   └── App.jsx                 # Application layout & state management
│   ├── index.html                  # HTML5 entry point
│   └── package.json                # Frontend dependencies
├── ai/                             # Autonomous reasoning & NLP models
├── graph/                          # Network centrality & graph analytics
├── blockchain/                     # SHA-256 Merkle provenance hash-chain engine
├── data/                           # Canonical datasets (Case DL-2026-0412)
├── tests/                          # Automated pytest suite (71 tests)
└── README.md                       # This documentation
```

---

## ⚡ Quickstart & Local Installation

### Prerequisites
- **Python 3.11+**
- **Node.js 18+ & npm**
- **Git**

### 1. Clone & Setup Backend
```bash
git clone https://github.com/Yamadakun101/VIDUR.git
cd VIDUR

python -m venv .venv
# Windows PowerShell:
.\.venv\Scripts\activate
# Linux/macOS:
source .venv/bin/activate

pip install -r backend/requirements.txt
python -m uvicorn backend.app.main:app --host 0.0.0.0 --port 8001 --reload
```

### 2. Setup & Launch Frontend
```bash
cd frontend
npm install
npm run dev -- --port 5173 --host 0.0.0.0
```

### 3. Access Command Center & API Docs
- **Command Center Dashboard**: [`http://localhost:5173`](http://localhost:5173)
- **Interactive API Documentation**: [`http://localhost:8001/docs`](http://localhost:8001/docs)

---

## 🧪 Automated Testing

Verify the complete test suite (71/71 passing tests covering security, entity resolution, graph analytics, provenance hashing, and AI assistant grounding):

```bash
pytest
```

---

## 👥 Engineering Team & Ownership Matrix

| Developer | Core Responsibilities | Domain Ownership |
| :--- | :--- | :--- |
| **Sanjay** *(Lead Architect)* | System Architecture, AI Reasoning, Cryptographic Provenance, API Core | `ai/`, `graph/`, `blockchain/`, `backend/`, `tests/` |
| **Shaswat** *(Frontend Lead)* | Command Center UI, Cytoscape Graph Engine, Interactive Timelines | `frontend/` |
| **Anish** *(Backend & Forensics)* | FSL Data Pipeline, Synthetic Evidence Generators, Inter-Agency Mocks | `backend/app/services/`, `data/`, `mock_official_system/` |

---

<div align="center">
  <b>Project VIDUR • Autonomous Intelligence & Cryptographic Provenance Suite</b>
</div>
