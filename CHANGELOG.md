# Changelog

All notable changes to **VIDUR** are documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

---

## [Unreleased]

### Added
- Repository governance files: `LICENSE` (MIT), `CONTRIBUTING.md`, `CODE_OF_CONDUCT.md`, and this `CHANGELOG.md`.
- Continuous integration workflow (`.github/workflows/ci.yml`) running the pytest suite on every push and pull request.

---

## [0.1.0] - 2026-12-24

### Added
- **4-tier intelligence pipeline**: multi-source ingestion & cryptographic provenance → knowledge graph & entity resolution → REST API & security perimeter → command center UI.
- **Distributed knowledge graph** powered by Cytoscape.js with Brandes betweenness centrality, degree centrality, power-iteration PageRank, and Louvain modularity clustering.
- **Autonomous AI investigative assistant** with case-aware retrieval over the live graph and evidence.
- **Zero-trust cryptographic provenance**: SHA-256 Merkle hash-chain, Ed25519 signatures, Argon2id + JWT RBAC, HMAC-SHA-256 nonces.
- **Forensic intelligence suite**: 8 Forensic Science Laboratory (FSL) disciplines with chain-of-custody tracking.
- **Canonical synthetic demonstration dataset** (case `DL-2026-0412`) — fully fictional.
- **71-test automated suite** covering security, API, AI assistant, provenance, entity resolution, forensics, and graph analytics.

### Changed
- Rebranded the full codebase and documentation to **VIDUR**.
- Rewritten `README.md` with architecture diagrams, module documentation, API reference, and quickstart.

---

[Unreleased]: https://github.com/Yamadakun101/VIDUR/compare/v0.1.0...HEAD
[0.1.0]: https://github.com/Yamadakun101/VIDUR/releases/tag/v0.1.0
