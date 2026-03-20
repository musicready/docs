#!/usr/bin/env python3
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

CHECKLIST = [
    {
        "name": "layers syntax promoted into canonical RFC",
        "patterns": [
            ("MRS-Specification-RFC.mdx", r"## 11\. Data Model"),
            ("MRS-Specification-RFC.mdx", r"Layers"),
            ("MRS-Specification-RFC.mdx", r"\(layer 1"),
        ],
    },
    {
        "name": "lyrics-pass lane bundle promoted into canonical RFC",
        "patterns": [
            ("MRS-Specification-RFC.mdx", r"lyrics-pass"),
            ("MRS-Specification-RFC.mdx", r"Lyric writing and alignment"),
        ],
    },
    {
        "name": "lyrics-pass lane bundle represented in quick reference",
        "patterns": [
            ("appendix/quick-reference.mdx", r"lyrics-pass"),
            ("appendix/quick-reference.mdx", r"Lyric writing and alignment|Write lyrics"),
        ],
    },
    {
        "name": "lyrics-pass lane bundle represented in agent operations guide",
        "patterns": [
            ("agentic-operations.mdx", r"lyrics-pass"),
            ("agentic-operations.mdx", r"Lyric writing and alignment|Write lyrics"),
        ],
    },
    {
        "name": "constraint rules promoted into canonical RFC",
        "patterns": [
            ("MRS-Specification-RFC.mdx", r"CONST-001"),
            ("MRS-Specification-RFC.mdx", r"Constraint Rules"),
        ],
    },
    {
        "name": "extended musical rule set promoted into canonical RFC",
        "patterns": [
            ("MRS-Specification-RFC.mdx", r"MUSIC-006"),
            ("MRS-Specification-RFC.mdx", r"Large melodic leap"),
        ],
    },
    {
        "name": "quick reference uses canonical working-set field names",
        "patterns": [
            ("appendix/quick-reference.mdx", r"`:task`"),
        ],
    },
    {
        "name": "quick reference covers working-set permission fields",
        "patterns": [
            ("appendix/quick-reference.mdx", r"`:bundle`"),
            ("appendix/quick-reference.mdx", r"`:allowed-ops`"),
        ],
    },
    {
        "name": "grammar summary uses canonical working-set field names",
        "patterns": [
            ("appendix/grammar-summary.mdx", r"':task' STRING|:task"),
        ],
    },
    {
        "name": "placeholder syntax promoted into canonical RFC",
        "patterns": [
            ("MRS-Specification-RFC.mdx", r"\(placeholder\b"),
            ("MRS-Specification-RFC.mdx", r"validation-level"),
        ],
    },
    {
        "name": "sketch rhythm syntax promoted into canonical RFC",
        "patterns": [
            ("MRS-Specification-RFC.mdx", r"\(sketch-rhythm\b"),
        ],
    },
    {
        "name": "harmony-plan syntax promoted into canonical RFC",
        "patterns": [
            ("MRS-Specification-RFC.mdx", r"\(harmony-plan\b"),
        ],
    },
    {
        "name": "placeholder operations documented in canonical RFC",
        "patterns": [
            ("MRS-Specification-RFC.mdx", r"resolve-placeholder"),
            ("MRS-Specification-RFC.mdx", r"refine-placeholder"),
        ],
    },
    {
        "name": "draft-state syntax represented in grammar summary",
        "patterns": [
            ("appendix/grammar-summary.mdx", r"placeholder|sketch-rhythm|harmony-plan|resolve-placeholder|refine-placeholder"),
        ],
    },
    {
        "name": "draft-state syntax quick reference coverage",
        "patterns": [
            ("appendix/quick-reference.mdx", r"placeholder|validation-level|sketch-rhythm|harmony-plan"),
        ],
    },
]

CONTRADICTIONS = [
    {
        "name": "revision history mentions :sec-start without current spec support",
        "if_all": [
            ("appendix/revision-history.mdx", r":sec-start"),
        ],
    },
    {
        "name": "validation rule code mismatch for STRUCT-004",
        "if_all": [
            ("MRS-Specification-RFC.mdx", r"\| STRUCT-004 \| ERROR \| Reference to non-existent UUID \|"),
            ("validation-rules.mdx", r"\| STRUCT-004 \| ERROR \| Duration overflow \(exceeds measure\) \|"),
        ],
    },
    {
        "name": "structural-index optionality contradiction",
        "if_all": [
            ("MRS-Specification-RFC.mdx", r"\(structural-index <index-content>\)\s*; OPTIONAL"),
            ("MRS-Specification-RFC.mdx", r"All top-level sections except `overlays`, `alternatives`, and `layout` are REQUIRED"),
        ],
    },
    {
        "name": ":at marked required in quick reference despite RFC saying not required in storage",
        "if_all": [
            ("appendix/quick-reference.mdx", r"\| `:at` \| Absolute beat position \| Orchestrator \(derived\) \|"),
            ("MRS-Specification-RFC.mdx", r"The `:at` field \(absolute position\) is NOT required in storage"),
        ],
    },
    {
        "name": "grammar summary says :at appears in stored MRS-S despite RFC saying not required",
        "if_all": [
            ("appendix/grammar-summary.mdx", r"it appears in stored MRS-S"),
            ("MRS-Specification-RFC.mdx", r"The `:at` field \(absolute position\) is NOT required in storage"),
        ],
    },
    {
        "name": "measure content uses player id for instrument change while spec says instrument ids in measures",
        "if_all": [
            ("MRS-Specification-RFC.mdx", r"\(woodwind-2\s+\(instrument-change"),
            ("MRS-Specification-RFC.mdx", r"In measure content, use \*\*instrument ID\*\* \(not player ID\)"),
        ],
    },
    {
        "name": "validation rule code mismatch for MUSIC-002",
        "if_all": [
            ("MRS-Specification-RFC.mdx", r"\| MUSIC-002 \| ERROR \| Duration overflow \(exceeds measure\) \|"),
            ("validation-rules.mdx", r"\| MUSIC-002 \| ERROR \| Span endpoints reversed \(from > to\) \|"),
        ],
    },
    {
        "name": "quick reference marks :source-hash optional despite working-set docs requiring it",
        "if_all": [
            ("appendix/quick-reference.mdx", r"\| `:source-hash` \| No \|"),
            ("working-set-envelope.mdx", r"\| `:source-hash` \| string \| SHA-256 hash of source state \(conflict detection\) \|"),
        ],
    },
    {
        "name": "quick reference uses :task-context while canonical docs use :task",
        "if_all": [
            ("appendix/quick-reference.mdx", r"`:task-context`"),
            ("working-set-envelope.mdx", r"\| `:task` \| string \| Natural language task description \|"),
        ],
    },
    {
        "name": "grammar summary uses :task-context while canonical docs use :task",
        "if_all": [
            ("appendix/grammar-summary.mdx", r"task-context"),
            ("working-set-envelope.mdx", r"\| `:task` \| string \| Natural language task description \|"),
        ],
    },
    {
        "name": "RFC still mentions unsupported derived field :sec-start",
        "if_all": [
            ("MRS-Specification-RFC.mdx", r":sec-start"),
        ],
    },
    {
        "name": "glossary still mentions unsupported derived field :sec-start",
        "if_all": [
            ("appendix/glossary.mdx", r":sec-start"),
        ],
    },
]

UNRESOLVED_PATTERNS = [
    re.compile(r"\bTBD\b"),
    re.compile(r"\bTODO\b"),
    re.compile(r"\bFIXME\b"),
    re.compile(r"\bplaceholder\b.*\bTBD\b", re.IGNORECASE),
]
UNRESOLVED_FILES = [
    ROOT / "draft-states.mdx",
    ROOT / "problem-and-approach.mdx",
    ROOT / "appendix/revision-history.mdx",
]


def read(rel):
    return (ROOT / rel).read_text(encoding="utf-8")


def has(rel, pattern):
    return re.search(pattern, read(rel), re.MULTILINE | re.DOTALL) is not None


missing = []
for item in CHECKLIST:
    ok = all(has(rel, pattern) for rel, pattern in item["patterns"])
    if not ok:
        missing.append(item["name"])

contradictions = []
for item in CONTRADICTIONS:
    if all(has(rel, pattern) for rel, pattern in item["if_all"]):
        contradictions.append(item["name"])

unresolved_hits = []
for path in UNRESOLVED_FILES:
    text = path.read_text(encoding="utf-8")
    for lineno, line in enumerate(text.splitlines(), start=1):
        for pattern in UNRESOLVED_PATTERNS:
            if pattern.search(line):
                unresolved_hits.append(f"{path.relative_to(ROOT)}:{lineno}:{line.strip()}")
                break

metric = len(missing) + len(contradictions) + len(unresolved_hits)

print(f"METRIC syntax_gaps={metric}")
print(f"METRIC missing_topics={len(missing)}")
print(f"METRIC contradictions={len(contradictions)}")
print(f"METRIC unresolved_markers={len(unresolved_hits)}")
print()
print("Missing topics:")
for name in missing:
    print(f"- {name}")
print("Contradictions:")
for name in contradictions:
    print(f"- {name}")
print("Unresolved markers:")
for hit in unresolved_hits[:20]:
    print(f"- {hit}")
if len(unresolved_hits) > 20:
    print(f"- ... and {len(unresolved_hits) - 20} more")
