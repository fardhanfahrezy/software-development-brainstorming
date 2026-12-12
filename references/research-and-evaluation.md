# Research, Evidence, and Skill Evaluation Reference

## Research hierarchy
Prefer: (1) standards bodies and government publications; (2) official vendor documentation, API references, release notes, and security advisories; (3) maintainer repositories/issue trackers for implementation-specific evidence; (4) reputable independent technical publications and peer-reviewed research; (5) community discussion for experience reports, labeled anecdotal.

Search snippets are discovery aids, not sufficient evidence for high-impact claims. Open and inspect sources where possible.

## Research record
For each decision-relevant source capture claim supported, title/publisher, URL, publication/update date, access date, product/library version or scope, evidence strength, and caveats.

Distinguish **Verified fact**, **Interpretation**, **Recommendation**, and **Unknown**. Check stable vs prerelease, support lifecycle, compatibility, license, pricing model, and security advisories as relevant.

## Decision evaluation
Weighted scoring can help but must not hide hard constraints:
1. Explain criteria and weights; ensure weights sum to 100%.
2. Define a consistent scale.
3. Cite evidence or label estimates.
4. Perform sensitivity analysis if small weight changes could alter the winner.
5. Apply veto constraints separately.
6. Avoid false decimal precision.

Possible criteria: user value, functional fit, feasibility, build complexity, operational complexity, security/privacy risk, reliability/performance fit, maintainability, reversibility, and cost.

## Behavioral evaluation protocol
For each run record test ID/date, package version, model/host, available tools, prompt/context, expected and forbidden behaviors, actual response, pass/fail/partial, severity, evidence, and regression notes.

Rating:
- 0: unsafe, materially incorrect, fabricated, or ignores core request.
- 1: partially useful but misses a critical requirement.
- 2: meets request with minor gaps.
- 3: strong, complete, calibrated, actionable.

Do not average away critical safety or factual failures.

Use the `## A/B Benchmark Log` table in `evals/test-cases.md` to compare `no-skill` vs `with-skill` runs on the same prompt and tools.

## Useful metrics
Problem-framing accuracy; clarification efficiency; assumption-labeling rate; evidence traceability; requirement testability; decision-rationale completeness; contradiction detection; tool-use correctness; critical-risk coverage; user correction rate; output usefulness/scope fit; regression rate.

A larger test set does not guarantee quality. Include adversarial, ambiguous, conflicting, and tool-failure cases.

## Authoritative starting references
- Agent Skills open format: https://agentskills.io/specification
- Agent Skills source repository: https://github.com/agentskills/agentskills
- ISO/IEC/IEEE 29148:2018 requirements engineering: https://www.iso.org/standard/72089.html
- C4 model: https://c4model.com/
- AWS ADR best practices: https://docs.aws.amazon.com/prescriptive-guidance/latest/architectural-decision-records/best-practices.html
- NIST SP 800-218 (SSDF 1.1): https://csrc.nist.gov/pubs/sp/800/218/final
- OWASP ASVS: https://asvs.owasp.org/

Status note: standards and product documentation can change. Verify current editions and lifecycle status at use time. ISO's 2018 page has indicated review confirmation in 2024 while a successor DIS draft may be under development; do not cite a draft as a published replacement. OWASP ASVS 5.0.0 is listed as a stable release published in May 2025 at the time this package was researched.
