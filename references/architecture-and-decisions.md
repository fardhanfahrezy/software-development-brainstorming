# Architecture and Technical Decision Reference

## Deep reasoning stress-test (Anti-shallow design)
Before finalizing any complex design, test it explicitly against these 5 lenses:
1. **Trust & auth boundaries:** Who can read/mutate each resource (`IDOR`/tenant isolation), where do untrusted inputs enter, and what happens if a token or client is compromised?
2. **Concurrency & double-execution:** What breaks if two requests mutate the same record at once, a webhook arrives twice, or a user double-clicks submit?
3. **Partial failure & backpressure:** When step 2 of 3 fails or a dependency stalls, how do timeouts, retries, dead-letter queues, and compensating actions prevent corrupt state?
4. **Schema evolution & invariants:** Which business invariants must hold in the database itself, and how do live schemas evolve zero-downtime without breaking active clients?
5. **Observability & cost ceiling:** How are incidents traced (`correlation IDs`, metrics/alerts) and what grows unboundedly (`O(n^2)`, unbounded queues, LLM token spikes) as volume scales 10x?
6. **Conformance & single-owner boundary:** During code/design review, catch layer leaks (e.g., Controller bypassing Service into Repository), dual writers mutating shared invariants with conflicting rules, and fake concurrency tests (mock/dummy tables instead of production code/DB); recommend automated fitness checks (`ArchUnit`, `dependency-cruiser`/ESLint boundaries) in the plan.

## Architecture decision heuristics (When A vs B)
Do not choose architecture from fashion; decide from team topology, data ownership, failure tolerance, and change drivers:
- **Modular monolith vs Microservices:** Start with a modular monolith when one team owns the domain, deployment cadence is shared, and cross-module joins/transactions matter. Split into services only when independent scaling, isolation, or autonomous team deployments justify network latency, partial failure, and distributed observability overhead.
- **Sync HTTP/RPC vs Async Queue/Event:** Use synchronous calls when the caller needs an immediate authoritative answer (`auth`, balance check, validation). Use queues/events when work is slow (`email`, PDF, webhooks, LLM batch), bursty, or requires decoupling retries from user latency.
- **SQL (ACID) vs NoSQL/Document:** Default to relational SQL when data has evolving relationships, reporting queries, or multi-record invariants (`orders + inventory`). Choose document/KV stores only when access patterns are fixed by key/partition or horizontal write sharding is a verified bottleneck.
- **Strong vs Eventual consistency:** Require strong consistency for money, inventory locks, unique claims, and permissions. Accept eventual consistency for analytics, search indexes, feeds, and notifications—always defining staleness bounds and reconciliation.

## Decomposition & Diagramming
Use progressive C4 detail (Context -> Containers -> Components -> Code only if needed). Use valid Mermaid syntax by default unless plain-text ASCII is requested: Context/Container for system boundaries, Sequence for multi-actor runtime flows, ERD for data models, and State diagrams for lifecycles. Quote node labels containing parentheses or punctuation (e.g., `api["API Gateway (v2)"]`) and align every node with written specs.

## Data design & state machines
For core entities define owner/source of truth, identifier, invariants, sensitivity, retention/deletion, and read/write patterns. For stateful workflows (`order`, `payment`, `approval`), define valid transitions, terminal states, invalid-transition errors, optimistic/pessimistic locks, and idempotency keys against double-submit or retries.

## Zero-downtime migration
When modifying live schemas or extracting modules, use expand-contract: add backward-compatible columns/tables first, dual-write or backfill idempotently, flip reads behind flags, verify parity, then remove legacy structures. Separate code rollback from data rollback whenever writes are destructive.

## API & distributed failure heuristics
- **Contract essentials:** Specify auth/object ownership check, input validation, consistent error envelope, pagination/filtering, idempotency keys on non-idempotent writes, timeouts, rate limits, and webhook signature + replay protection.
- **Network boundaries:** Every remote call needs a timeout, bounded retry with backoff + jitter (only on idempotent or safe operations), dead-letter handling for exhausted jobs, and correlation IDs. Never claim "exactly once" delivery without explicit deduplication keys.

## AI/LLM, no-code, and non-web domains
- **Deterministic vs Prompt vs RAG vs Fine-tune:** Prefer deterministic rules first; use structured prompting when logic is fuzzy; add RAG when answers depend on changing external knowledge; fine-tune only for strict style/latency after golden eval sets prove prompting/RAG insufficient. Always enforce structured output validation, caching/routing, token/latency budgets, and provider fallbacks.
- **No-code / automation vs custom build:** Choose spreadsheets, SaaS, or workflow tools (`n8n`/`Zapier`) when rules change weekly, volume is low, and custom security/state boundaries are minimal.
- **Non-web domains:** For CLI/SDKs prioritize exit codes, `stdin`/`stdout`, config precedence, and `semver`; for mobile offline prioritize local storage, conflict rules (`LWW`/`CRDT`), and app-store limits; for data/ETL prioritize schema evolution, idempotent backfills, and late-arriving data.

## Back-of-the-envelope capacity & cost math
Show explicit formulas and labeled assumptions (`DAU`, peak QPS, payload KB, retention days, LLM input/output tokens per request) so numbers can be adjusted easily. Never invent vendor unit prices; mark unverified pricing `TBD`.

## Architecture Decision Record & Technical Debt
Record ADRs for costly-to-reverse decisions (include drivers, options, consequences, risks, and `Superseded` links). Track technical debt only when design shortcuts carry real ongoing interest, naming principal, interest, trigger to fix, and owner.
