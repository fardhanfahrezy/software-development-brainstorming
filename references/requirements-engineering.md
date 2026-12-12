# Requirements Engineering Reference

**On-demand formal mode:** Load and apply the full 9 ID prefixes (`BR-###`..`TC-###`), `"The system shall..."` / `"Sistem harus..."` phrasing, and 14-chapter SRS outline **only** when the user explicitly requests formal requirements, use cases, traceability, or an SRS. For casual daily brainstorming, keep the 4 lightweight session states (`Confirmed`, `Assumption`, `Decision`, `TBD`).

**Status alignment (Daily -> Formal):** `Confirmed` / `Assumption` -> `Draft` (SRS/Req); `Decision` -> `Approved` (SRS/Req) or `Accepted` (ADR); replaced choices -> `Superseded`.

## Requirement hierarchy
1. **Stakeholder need:** outcome/capability a stakeholder needs.
2. **Business requirement:** organizational objective, policy, or business outcome.
3. **System/software requirement:** externally observable obligation or quality constraint assigned to the system/software.
4. **Design constraint:** restriction on acceptable implementation choices.
5. **Acceptance criterion:** condition used to decide whether a story, feature, or deliverable is acceptable.
6. **Test case:** repeatable procedure with preconditions, actions, and expected result.

Do not silently transform a stakeholder wish into a binding system requirement.

## Requirement quality
A good requirement is necessary, singular, clear, feasible, consistent, verifiable, traceable, and uniquely identified.

Prefer clear obligation statements matching the user's language:
- English: “The system shall reject a password-reset token after its configured expiry.”
- Indonesian: “Sistem harus menolak token reset kata sandi setelah masa berlakunya berakhir.”

Avoid “fast”, “easy”, “secure”, “intuitive”, and “robust” unless made measurable in context. For performance, define percentile, workload, measurement point, and environment. Do not invent thresholds. In final Build-Ready SRS statements, also ban actorless passive rules (e.g., “data is validated” without naming the owning component and exact validation rule) and open-ended hand-waving (“etc.”, “dll.”, “dsb.”, “if needed”).

**Ambiguous vs Build-Ready contrast:**
- *Ambiguous (forbidden):* “Order data is validated cleanly, stock is updated fast, etc.”
- *Build-Ready (required):* “`OrderService` shall reject `POST /api/orders` with `HTTP 400` if `quantity < 1` or `product.active = false`, and execute atomic conditional stock decrement in `StockRepository` before commit (latency target: `p95 <= TBD ms` at `TBD req/s`).”

## Functional requirement template
- ID:
- Name:
- Statement: The system shall ...
- Rationale/source:
- Actor or trigger:
- Preconditions:
- Main behavior:
- Alternate/error behavior:
- Priority:
- Acceptance criteria:
- Verification method:
- Dependencies:
- Status: Draft / Reviewed / Approved / Deferred / Rejected / Superseded

## Non-functional requirement template
- ID and quality attribute:
- Measurable statement:
- Measurement condition and workload:
- Target/threshold:
- Environment:
- Verification method:
- Rationale/source:
- Priority and status:

Consider performance, capacity, availability, reliability, security, privacy, usability, accessibility, compatibility, portability, maintainability, observability, recoverability, data integrity, scalability, and cost efficiency as relevant.

## Use case structure
ID/name; primary/supporting actors; goal; trigger; preconditions; main success scenario; alternate flows; exception flows; postconditions; related requirements; acceptance tests.

Use cases describe meaningful actor goals, not every button.

## User stories, UI states, and acceptance criteria
A story can use: “As a [role], I want [capability], so that [outcome].”

Given/When/Then is useful:
- Given a valid, active account
- When the user submits a correct one-time code
- Then the system establishes the authenticated session

Include negative and boundary behavior when risk warrants it. For user-facing workflows, check empty, loading, error, offline, and permission-denied states plus timezone, currency/rounding, and localization rules.

## SRS guidance
For complex SRS deliverables, reject shallow happy-path bullet lists and enforce completeness across every core workflow:
- **Business & Functional depth:** Pair `BR-###` policy/invariants with atomic `FR-###` statements covering main, alternate, invalid-input, concurrency/idempotency, and authorization-failure flows.
- **Use cases (`UC-###`) & UI edges:** Include preconditions, postconditions, alternate/exception flows, and UI states (`empty`, `loading`, `error`, `offline`, `permission-denied`).
- **Measurable NFRs (`NFR-###`):** Specify metric, target/percentile, workload, and environment (or mark unknown thresholds `TBD` with owner/resolution method—never vague adjectives).
- **Data & Interfaces (`DR-###`, `INT-###`, `SEC-###`):** Define entities, relationships/ERD, legal/illegal state transitions, validation/retention rules, API error envelopes/idempotency, and threat/abuse controls.
- **Closed-loop traceability:** Link every `Need/BR -> FR/NFR/SEC -> Owning Module/Entity/Interface -> AC-### (Given/When/Then) / TC-###` with zero orphan requirements.
- **Draft vs Build-Ready gate & Zero-Overlap:** Keep status `Draft` while blocking `TBD`s remain. Assign exactly one owning module/service per business rule, state transition, and table write (zero overlap), and pass a **Builder Self-Check** (routes, role matrix, validation, error envelope, invariants, UI states, env config, and post-revision cross-ID consistency) before marking `Approved (Build-Ready)`.

Use `templates/srs-outline.md` for the 14-chapter SRS structure.

ISO/IEC/IEEE 29148:2018 is a relevant requirements-engineering reference. Check current status before asserting an edition is current. Do not claim compliance merely because a document uses a similar outline.

## Traceability
Map Stakeholder Need -> Business Requirement -> System/Software Requirement -> Design Element -> Test Case -> Implementation/Release.

Track missing links: requirements with no source or verification method; tests with no requirement/risk rationale; design elements with no requirement or explicit architecture rationale; changed requirements without impact analysis.

## Change control
Record request/origin/reason; identify affected IDs and versions; analyze impact on workflows, interfaces, data, architecture, security, tests, migration, cost, and schedule; identify risks; obtain approval; update source artifacts and traceability; preserve history. After any partial or full SRS edit, run a cross-ID consistency check verifying zero orphan, duplicate, or broken `BR/FR/NFR/DR/INT/SEC/UC/AC/TC` links across chapters and `## 12. Traceability matrix`.

## TBD policy
Every TBD should include missing information, why it matters, owner if known, resolution method, target date if known, and downstream decisions blocked. Never fill a TBD with invented details.
