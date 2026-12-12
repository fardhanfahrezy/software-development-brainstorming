# Changelog

## 2.3.0
- Integrated high-ROI pre-implementation patterns from `obra/superpowers`: **Builder Self-Check** (auditing SRS/designs as a builder who cannot re-ask the user before declaring `Build-Ready`), **Play It Back & Multi-Project Split** (150–250 word fact-vs-proposal playback and splitting independent systems), and **single-owner module + verification mapping** alongside anti-yes-man conformance checks.
- Strengthened **Logical Feasibility Rejection Gate** (refusing impossible constraints explicitly with realistic alternatives), **Zero-Ambiguity Ban** (with explicit Ambiguous vs Build-Ready contrast examples), **post-revision cross-ID consistency checks**, and **Zero-Overlap / Build-Ready Web & App coverage** in `references/` and `templates/srs-outline.md` / `templates/implementation-plan.md` (route/role access matrix, module ownership map, env/runtime config, traceability owning-module column).
- Added behavioral evals `SB-035`–`SB-037` (total 37 cases) in `evals/test-cases.md` and updated `README.md`.

## 2.2.0
- Streamlined `SKILL.md` to a ~100-line thinking-partner core with a 7-stage silent `## Internal Thinking Framework`, tiered `## Response Contract` (keeping simple Q&A short while enforcing 6-step deep reasoning and full `BR/FR/NFR/DR/INT/SEC/UC/AC` complexity for complex designs/SRS across different LLMs), few-shot anchors, and non-tool host fallback.
- Added anti-shallow 5-lens reasoning stress-test in `references/architecture-and-decisions.md`, complex SRS completeness standard in `references/requirements-engineering.md`, inline structural depth prompts in `templates/srs-outline.md`, and `SB-034` in `evals/test-cases.md`.
- Simplified daily tracking to 4 core states (`Confirmed`, `Assumption`, `Decision`, `TBD`), moving 9-ID / 14-chapter SRS ceremony to on-demand formal mode in `references/requirements-engineering.md`.
- Added long-session continuity rule: inspect existing session briefs on start and offer saving `templates/session-brief.md` on major decisions or pivots.
- Converted keyword lists in `references/architecture-and-decisions.md` and `references/security-and-quality.md` into *when-to-choose* decision heuristics and risk-tier verification rules.
- Added concrete input fixtures (`SB-011`, `SB-017`, `SB-018`, `SB-025`, `SB-031`) and an `A/B Benchmark Log` to `evals/test-cases.md` and `references/research-and-evaluation.md`.
- Updated `scripts/validate_skill.py` `REQUIRED` headings and added `.gitignore` for local Git versioning.

## 2.1.0
- Fixed `SKILL.md` contradictions around `metadata.language`, implementation handoff, one-question vs `TBD` drafting, and mid-session change propagation.
- Moved untrusted-data / prompt-injection defense to global Operating Principles, added workspace secret protection, and defined non-abuse design boundaries.
- Added brownfield repo inspection, cross-turn constraint drift checks, messy stakeholder conflict extraction, production incident triage, Mermaid diagram defaults, and chat-vs-file output rules.
- Removed duplicated rule prose from `SKILL.md` and merged duplicate `## References` sections for tighter progressive disclosure.
- Expanded `references/` and `templates/` for state machines, zero-downtime migrations, UI edge states, capacity/cost math, AI/non-web domains, regulatory triggers, and vertical slicing.
- Fixed `scripts/validate_skill.py` CRLF/frontmatter/YAML parsing bugs, added cross-file link and unique-eval validation, added `--self-test`, and expanded `evals/test-cases.md` to 33 cases (`SB-001`..`SB-033`).

## 2.0.0
- Reframed the skill as an adaptive engineering thinking partner.
- Added explicit problem validation, epistemic states, research provenance, modular references, templates, behavioral evals, and package validator.

## 1.x
- Initial baseline skill version.
