# Autoresearch: MRS song representation completeness

## Objective
Improve MRS so it can concretely represent real songs, chart workflows, and multi-source evidence fusion — not just remain internally consistent as prose. The benchmark is now capability-based: a deterministic corpus of song-representation requirements checks whether the canonical docs explicitly support real needs across three layers:
- song semantics
- worship/chart workflows
- evidence fusion and provenance

## Metrics
- **Primary**: `representation_gaps` (unitless, lower is better)
- **Secondary**: `song_semantic_gaps`, `chart_workflow_gaps`, `evidence_fusion_gaps`

## How to Run
`./autoresearch.sh` — outputs `METRIC representation_gaps=...` and secondary metrics.

## Files in Scope
- `MRS-Specification-RFC.mdx` — canonical RFC; primary target for representational completeness
- `benchmarks/song_representation_capabilities.json` — concrete benchmark corpus of song/chart/evidence capabilities
- `tools/song_representation_benchmark.py` — deterministic benchmark harness for the capability corpus
- `appendix/*.mdx` — support docs that may need alignment after canonical changes
- `data-model.mdx` — supporting semantic model docs if canonical features are promoted or clarified
- `agentic-operations.mdx` — may need alignment if new canonical capabilities affect workflows
- `autoresearch.sh` — benchmark entrypoint

## Off Limits
- Licensing files
- Branding/legal docs
- Unrelated non-MRS content

## Constraints
- Keep the spec human-readable.
- Do not merely add keywords; improve representational clarity with explicit semantics and examples.
- Prefer concrete support for real song use cases over abstract feature growth.
- Benchmark must remain deterministic and fast.
- Avoid overfitting: if a capability is added to the benchmark, it should correspond to a real representational need.

## What's Been Tried
- Earlier autoresearch phases improved syntax/doc parity across the RFC, grammar summary, quick reference, glossary, and side guides.
- That consistency work was useful foundation, but it did not directly optimize whether MRS can represent real songs, chart workflows, or evidence-fusion needs.
- Current phase shifts to a concrete capability corpus covering three layers: canonical song semantics, practical chart/worship workflows, and provenance/confidence/evidence-fusion support.
- Initial concrete gaps included song-specific section labels, capo/chart semantics, chord-over-lyric attachment, and pickup measures; those are now addressed canonically.
- Next likely frontier is stronger evidence-fusion support: first-class provenance and confidence, explicit conflicting-hypothesis modeling, and a clearer distinction between canonical chart truth and performed/audio divergence.
- After that, likely concrete gaps are Nashville-number friendliness for worship charts, explicit audio-time alignment, and lyric-sheet variant handling across multiple sources.
- Audio alignment is especially important not to hand-wave: the benchmark should require explicit audio-span semantics in seconds, not just prose mentioning audio.
- Additional likely blind spots are explicit song-form regions (not just prose names like “chorus”) and lyric melisma/extension semantics across multiple notes.
