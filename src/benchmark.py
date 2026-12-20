"""Benchmark runner for symptom triage accuracy."""

from dataclasses import dataclass


@dataclass
class Case:
    case_id: str
    vignette: str
    gold_esi: int


def score(predictions: dict, gold: dict) -> float:
    """Exact ESI-level agreement over the evaluated cases."""
    if not gold:
        raise ValueError("empty gold set")
    hits = sum(1 for key, level in gold.items() if predictions.get(key) == level)
    return hits / len(gold)
