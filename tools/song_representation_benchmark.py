#!/usr/bin/env python3
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CORPUS = ROOT / "benchmarks/song_representation_capabilities.json"


def load_text(rel):
    return (ROOT / rel).read_text(encoding="utf-8")


def has_pattern(rel, pattern):
    return re.search(pattern, load_text(rel), re.IGNORECASE | re.MULTILINE | re.DOTALL) is not None


items = json.loads(CORPUS.read_text(encoding="utf-8"))
missing = []
counts = {"song_semantics": 0, "chart_workflows": 0, "evidence_fusion": 0}

for item in items:
    supported = all(has_pattern(rel, pattern) for rel, pattern in item["patterns"])
    if not supported:
        missing.append(item)
        counts[item["category"]] += 1

metric = len(missing)
print(f"METRIC representation_gaps={metric}")
print(f"METRIC song_semantic_gaps={counts['song_semantics']}")
print(f"METRIC chart_workflow_gaps={counts['chart_workflows']}")
print(f"METRIC evidence_fusion_gaps={counts['evidence_fusion']}")
print()
print("Missing capabilities:")
for item in missing:
    print(f"- [{item['category']}] {item['id']}: {item['description']}")
