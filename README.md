# AI Coding Interview Coach

A learn-by-building portfolio project that grows from Python + DSA fundamentals into a full AI-powered coding interview coach.

## Why this project exists

The goal is not to hide behind AI libraries. The project is intentionally staged so the core software-engineering and interview skills come first:

1. Python fundamentals and clean project structure
2. Data structures and algorithm problem modeling
3. Test execution and progress tracking
4. FastAPI backend
5. SQLite persistence and analytics
6. RAG over your own notes and solved problems
7. AI interviewer agent
8. Portfolio polish, CI, deployment, and interview-ready documentation

## Current milestone — Phase 1

Build the local Python core:

- represent coding problems with typed models
- load a small problem bank
- run submitted Python functions against test cases
- track pass/fail results
- expose a simple CLI
- test everything with pytest

## Run locally

```bash
python -m venv .venv
```

Windows:

```bash
.venv\Scripts\activate
pip install -e ".[dev]"
pytest
python -m interview_coach.cli
```

macOS/Linux:

```bash
source .venv/bin/activate
pip install -e ".[dev]"
pytest
python -m interview_coach.cli
```

## Practice workspace

Edit `solutions/two_sum.py` and implement `solve(nums, target)`. Return the matching indices in ascending order. The exercise is intentionally unfinished; the workspace smoke test is not a full solution grade. CLI execution is the next milestone.

## Roadmap

See `docs/ROADMAP.md`.

## Learning rule

Every major feature should answer three questions in `docs/LEARNING_LOG.md`:

- What did I build?
- What CS concept did I practice?
- What tradeoff or bug did I learn from?
