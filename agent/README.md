# Local agent core (phase 1)
Python 3.10+, standard library only. The original Seedance skill and MIT license are preserved.
The orchestrator accepts a backend implementing generate(system, user) -> str.
It plans a deterministic timeline, generates structured JSON, validates required fields and exact timestamps, and retries malformed responses at most twice by default.
Run tests from repository root: python -m unittest discover -s tests -v
This phase does not include a live LLM backend, UI, persistent memory, media analysis or engine-specific adapters. Semantic continuity and physics are prompt instructions, not verified guarantees. Ollama integration is the next phase.
