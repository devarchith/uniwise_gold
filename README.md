# UniWise Gold

> AI-powered in-store jewelry recommendation & customization platform.

## Overview

UniWise Gold helps jewelry store staff deliver personalized recommendations and enables customers to visualize custom pieces — all powered by LLM-based preference inference and a curated inventory model.

## Monorepo Structure

```
.
├── apps/
│   └── web/            # Next.js + TypeScript (staff/customer UI)
├── services/
│   └── api/            # FastAPI recommendation + customization API
├── ml/                 # Synthetic data generation, training, evaluation
├── infra/              # Docker Compose, deployment scripts
├── docs/               # PRD, architecture, contributing guide
└── .github/
    └── workflows/      # CI pipelines
```

## Phases

| Phase | Feature | Status |
|-------|---------|--------|
| 0 | Monorepo scaffold | ✅ Done |
| 1 | In-store recommendation (inventory + occasion) | 🔄 Next |
| 2 | Customization builder (template-based) | ⏳ Planned |
| 3 | Synthetic data gen + eval suite + ML reranker | ⏳ Planned |

## Quick Start

**API (Python 3.11+)**
```bash
cd services/api
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```

**Web (Node 20+)**
```bash
cd apps/web
npm install
npm run dev
```

**Full stack via Docker**
```bash
docker compose -f infra/docker-compose.yml up
```

## Contributing

See [docs/CONTRIBUTING.md](docs/CONTRIBUTING.md).

## Safety & Ethics

- No inference of sensitive attributes (skin tone, attractiveness, biometrics).
- Only safe signals used: occasion, budget, outfit color palette, metal/stone preferences.
