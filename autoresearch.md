# Autoresearch: MRS syntax completeness

## Objective
Improve the MRS specification so the syntax design is more complete, internally consistent, and implementation-ready. The benchmark focuses on measurable failure modes in the docs: missing canonical coverage for syntax that appears in side docs, internal contradictions across reference pages, and unresolved TODO/TBD-style markers in syntax-bearing docs. The current phase expands beyond draft states to cover validation-code consistency, lane-bundle coverage, and data-model features such as layers.

## Metrics
- **Primary**: `syntax_gaps` (unitless, lower is better)
- **Secondary**: `missing_topics`, `contradictions`, `unresolved_markers`

## How to Run
`./autoresearch.sh` — outputs `METRIC syntax_gaps=...` and secondary metrics.

## Files in Scope
- `MRS-Specification-RFC.mdx` — canonical RFC; primary target for syntax completion
- `appendix/grammar-summary.mdx` — compact grammar reference; must stay aligned with RFC
- `appendix/quick-reference.mdx` — compact syntax cheat sheet; must stay aligned with RFC
- `draft-states.mdx` — existing draft-state feature page exposing unresolved syntax/TBDs
- `mrs-s/*.mdx` — supporting storage-format docs that may need alignment
- `agentic-operations.mdx` — operation protocol overview that may need alignment
- `tools/spec_syntax_benchmark.py` — benchmark harness for this session
- `autoresearch.sh` — benchmark entrypoint

## Off Limits
- Licensing files
- Branding/legal docs
- Non-MRS unrelated content

## Constraints
- Keep the spec human-readable.
- Prefer clarifying existing design over adding speculative features.
- Benchmark must remain deterministic and fast.
- Changes should improve canonical RFC coverage, not only side docs.

## What's Been Tried
- Initial benchmark defined around measurable doc-level syntax gaps: missing canonical coverage, contradictions, and unresolved markers.
- Early likely targets identified from a quick read: draft-state syntax lives outside the main RFC, `:at` handling is inconsistent across docs, structural-index optionality looks contradictory, and instrument/player measure-content examples may conflict.
- First substantive pass integrated draft/sketch syntax into the canonical RFC, added placeholder operations, aligned grammar and quick-reference docs, clarified `structural-index` optionality, fixed `:at` wording, and rewrote unresolved `TBD` markers into explicit “pending/planned” language.
- Next likely phase: broaden the benchmark so it catches deeper spec drift instead of stopping at zero. Likely candidates include lane-bundle drift (`lyrics-pass`), validation error-code mismatches between the RFC and `validation-rules.mdx`, and features described in `data-model.mdx` but not yet surfaced canonically in the RFC (for example, layers).
- Current frontier after that pass: compare the RFC against `validation-rules.mdx` more comprehensively (not just one code), and pull remaining bundle/reference drift into the benchmark so zero means the validation story is aligned too.
- Another likely drift source is `appendix/quick-reference.mdx`, especially around Working Set fields where compact summaries can easily lag behind canonical field names, required/optional status, or permission-related fields such as `:bundle` and `:allowed-ops`.
- After quick-reference cleanup, remaining likely drift is in other appendix pages (`appendix/grammar-summary.mdx`, `appendix/glossary.mdx`) and stale mentions of unsupported derived fields like `:sec-start` that can survive across revisions.
- Another parity target is `agentic-operations.mdx`: it mirrors core protocol guidance, so missing lane bundles or renamed concepts there are likely to confuse implementers even when the canonical RFC is correct.
