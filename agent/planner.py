"""Deterministic timeline planning, independent of the LLM."""
from dataclasses import dataclass
from decimal import Decimal

@dataclass(frozen=True)
class Request:
    idea: str
    duration: float = 15
    step: float = 1
    engine: str = "Wan 2.2"
    style: str = "Smartphone realism"
    character: str = ""

    def __post_init__(self):
        if not self.idea.strip():
            raise ValueError("Idea is required")
        if not 0 < self.duration <= 60 or self.step not in (0.5, 1, 2):
            raise ValueError("Duration must be 0–60 seconds; step must be 0.5, 1 or 2")

def timeline(request):
    end = Decimal(str(request.duration))
    step = Decimal(str(request.step))
    start = Decimal(0)
    result = []
    while start < end:
        stop = min(start + step, end)
        result.append({"start": float(start), "end": float(stop)})
        start = stop
    return result
