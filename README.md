# Software Development Brainstorming v2.3.0

A portable, lean Agent Skill for pre-implementation product discovery, logical feasibility checks, brownfield architecture trade-offs, and build-ready SRS specifications.

## Key Capabilities

- **Abstract -> Structured -> Build-Ready SRS:** Splits multi-project prompts, uses *Play It Back* summaries (user facts vs AI proposals), rejects logically impossible requests with realistic alternatives, and runs a *Builder Self-Check* before declaring any SRS `Build-Ready`.
- **Zero overlap & zero ambiguity:** Enforces single-owner module boundaries, route/role matrices, runtime env specs, and measurable non-ambiguous requirement rules in formal SRS mode.
- **Lightweight daily tracking:** Uses 4 core states (`Confirmed`, `Assumption`, `Decision`, `TBD`) in `SKILL.md`, activating full 9-ID / 14-chapter SRS ceremony only when formally requested.
- **Problem & codebase first:** Inspects existing workspace files/schemas and any existing `session-brief.md` before asking questions, and compares `no-build` / `no-code` / `buy` / `extend` options before custom code.
- **Decision heuristics & safety:** Uses *when-to-choose-A-vs-B* rules, risk-tier security controls, architecture conformance checks, capacity math, prompt-injection/non-abuse boundaries, and mid-session pivot tracking.

## Contents

```text
software-development-brainstorming/
├── SKILL.md
├── README.md
├── CHANGELOG.md
├── LICENSE
├── references/
├── templates/
├── evals/
└── scripts/
```

## Installation

Install the entire folder into the skills directory supported by your Agent Skills-compatible product. Do not install only `SKILL.md`; companion references and templates are used by the instructions.

The package follows the common Agent Skills folder convention. Tool availability, skill discovery, and optional metadata support vary by host product. This package does not assume that a particular web search, shell, file, or code execution tool exists.

## Usage Guide

Once installed, the skill activates automatically when you brainstorm, design architecture, write specs, or review technical plans (or invoke it explicitly via your host's skill command).

### Common Prompts

| Goal | Example prompt | What to expect |
|---|---|---|
| **Explore a vague idea** | `"I want to build an app for campus organizations."` | Asks 1 high-value question before suggesting any stack. |
| **Add to an existing repo** | `"Inspect this repo and design real-time notifications fitting our stack."` | Reads manifests/schemas first; avoids incompatible designs. |
| **Draft without Q&A** | `"Skip questions—assume defaults and draft an MVP plan with TBDs."` | Produces a structured draft with labeled assumptions and `TBD`s. |
| **Organize messy notes** | `"Extract requirements from these meeting notes and flag conflicts: ..."` | Separates facts from assumptions and surfaces contradictions. |
| **Compare & estimate** | `"Compare monolith vs microservices and estimate load for 50k users."` | Shows trade-offs, reversibility, and explicit capacity formulas. |
| **Change a decision** | `"Switch our agreed DB from PostgreSQL to MongoDB."` | Traces ripple impact across data, APIs, tests, migration, and ADRs. |
| **Generate an artifact** | `"Create an SRS / ADR / test plan / implementation plan from this."` | Uses `templates/` in chat (ask explicitly to save files in `docs/`). |
| **Deep design / complex SRS** | `"Design full architecture and complex SRS for an escrow marketplace."` | Runs 6-step deep reasoning + full `BR/FR/NFR/DR/INT/SEC/UC/AC` traceability. |
| **Move to coding** | `"Implement DELETE /orders/:id using this agreed spec."` | Checks only fatal security/data blockers, then hands off to code. |

### Working Tips

- **Use Play It Back on fuzzy ideas:** Correct the AI's 150–250 word playback ("your facts vs AI proposals") early before locking decisions.
- **Demand Builder Self-Check before coding:** Only treat an SRS as ready to build when it passes `Builder Self-Check` (routes, role matrix, validation, error schema, invariants, env vars) with zero blocking `TBD`s.
- **Keep daily sessions light:** Confirm `Assumption` and `TBD` items before promoting them to `Decision`. Ask explicitly for formal `SRS` / `Test Plan` mode only when your project needs formal documentation.
- **Resume across sessions:** If a `session-brief.md` exists, point to it or keep it in the workspace so the skill reads it first; on long sessions or major pivots, accept the offer to save `templates/session-brief.md`.
- **Files vs chat:** Artifacts stay in chat by default. Say *"save to `docs/...`"* or *"update `SRS.md`"* when you want workspace files created or patched incrementally.

## Validation

Run:

```bash
python scripts/validate_skill.py
python scripts/validate_skill.py --self-test
```

This is a package sanity check (plus validator self-tests), not a behavioral benchmark or proof of platform compatibility.

For behavioral evaluation, run paired `no-skill` vs `with-skill` comparisons using `evals/test-cases.md` and record scores in its **A/B Benchmark Log**.

## Design Basis

Methods are informed by Agent Skills open format, ISO/IEC/IEEE 29148 requirements engineering, C4 architecture communication, ADR practices, NIST SP 800-218 SSDF, and OWASP ASVS. See `references/research-and-evaluation.md`.

This package is not certified against these standards and does not reproduce their full text.
