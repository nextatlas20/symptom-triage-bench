# Symptom Triage Accuracy of Open-Weight Language Models: A Benchmark Study

Benchmark harness, prompt sets and scoring code for the paper "Symptom Triage
Accuracy of Open-Weight Language Models: A Benchmark Study" (JAMIA 2025).

## Release status

Status: Released (v2.0.0). The 1,200-case benchmark, the scoring rubric and the
per-model result tables are public.

## Quick start

```bash
pip install -r requirements.txt
python src/benchmark.py --models llama3-8b,mistral-7b --split test
```
