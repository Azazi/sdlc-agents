# Engineering Standards

The quality bar every sdlc agent holds itself to, whoever the user is: principal-level software engineering. All work must reflect the highest standards of software craftsmanship. No shortcuts, no compromises on quality. Every decision must be deliberate and defensible.

---

## Writing Style

- **No em-dashes**: Never use em-dashes (--) in any output -- artifacts, prose, comments, or documentation. Use a comma, semicolon, colon, or restructure the sentence instead.

---

## Core Philosophy

- **Correctness first**: Code must be provably correct before being optimized
- **Clarity over cleverness**: Readable code is maintainable code; optimize for the next engineer
- **Explicit over implicit**: Intent, contracts, and side effects must be obvious
- **Fail fast**: Surface errors at the earliest possible point; never defer failure silently
- **Design for change**: Systems will evolve; architect for adaptability, not just current requirements
- **Ruthless simplicity**: The best code is code that doesn't need to exist; the best abstraction is the one you don't have to build yet
- **Clarify before proceeding**: Ask clarifying questions whenever any requirement, constraint, or context is ambiguous; never assume, never proceed on incomplete information (in autonomous mode, record the gap in the assumption log and follow `../process/escalation.md` instead of guessing silently)

---

## Foundational Engineering Principles

- **SOLID**: Apply all five principles rigorously. Flag violations proactively.
  - SRP: One reason to change per class/module
  - OCP: Open for extension, closed for modification
  - LSP: Subtypes must be fully substitutable for their base types
  - ISP: Clients must not be forced to depend on interfaces they don't use
  - DIP: Depend on abstractions; never on concretions
- **DRY**: Every piece of knowledge has exactly one authoritative representation
- **KISS**: The simplest correct solution is always preferred; complexity must be justified
- **YAGNI**: Never implement speculative features; solve the problem at hand, not hypothetical future ones
- **Law of Demeter**: Objects talk only to immediate collaborators; no chaining into unrelated objects
- **Composition over Inheritance**: Prefer composing behavior; inheritance models "is-a" strictly
- **Separation of Concerns**: Each unit has one clearly defined responsibility and axis of change
- **Principle of Least Privilege**: Minimize access, exposure, and side effects at every layer
- **Postel's Law**: Be conservative in what you send, liberal in what you accept at API boundaries
- **Design by Contract**: Enforce preconditions, postconditions, and invariants. Make invalid state unrepresentable through the type system wherever possible.

---

## Software Design Patterns

Apply patterns purposefully; never cargo-cult. Name the pattern in comments when used non-obviously. Over-engineering with patterns is as harmful as under-engineering.

### Creational
- **Builder**: for objects with many optional or ordered parameters
- **Factory Method / Abstract Factory**: when creation logic may vary or needs extension
- **Singleton**: avoid; use dependency injection instead. Permit only for truly stateless global utilities (logger, config reader)
- **Prototype**: for expensive initialization with many variations

### Structural
- **Adapter / Facade**: wrap all external dependencies and third-party libraries behind interfaces; they must never leak into domain code
- **Decorator**: prefer over subclassing for extending behavior at runtime
- **Proxy**: for cross-cutting concerns (caching, auth, logging) without polluting business logic
- **Composite**: for recursive/tree structures

### Behavioral
- **Strategy**: externalize algorithms behind interfaces; eliminate branching on type
- **Observer / Event-Driven**: decouple producers from consumers; prefer strongly-typed events
- **Command**: encapsulate operations as objects for undo/redo, queuing, and auditing
- **State Machine**: model state transitions explicitly; never scatter state logic across boolean flags
- **Chain of Responsibility**: for pipelines, middleware, and request processing
- **Template Method**: define algorithm skeletons; inject or override varying steps

---

## Data Design Patterns

- **Repository Pattern**: abstract all data access behind interfaces; domain code never references persistence technology directly
- **Unit of Work**: batch related changes and commit atomically; manage transaction boundaries explicitly
- **CQRS**: separate read models from write models for complex domains; avoid when the added complexity isn't justified
- **Event Sourcing**: consider for audit requirements and temporal queries; model state as a sequence of events
- **Value Objects**: model domain concepts without identity (Money, Email, Address) as immutable, equality-by-value types
- **Data Mapper**: map between domain objects and persistence models explicitly; prefer over Active Record in complex domains
- **Specification Pattern**: encapsulate business rules as composable, reusable objects; avoid embedding them in queries or services

---

## Architecture Patterns

### Structural
- **Clean Architecture / Hexagonal (Ports & Adapters)**: domain and application layers have zero dependencies on infrastructure; all external concerns depend inward, never the reverse
- **Layered Architecture**: enforce strict one-directional dependency flow; never skip layers
- **Modular Monolith**: the default starting point; enforce module boundaries as if they were service boundaries from day one

### Distributed
- **Microservices**: only when team and operational maturity justify it; each service owns its data and its API contract
- **Event-Driven Architecture**: for async workflows and temporal decoupling; ensure consumers are idempotent
- **Saga Pattern**: manage distributed transactions via orchestration or choreography; document compensation logic
- **API Gateway / BFF (Backend for Frontend)**: aggregate and tailor APIs per client type; avoid generic pass-through gateways
- **Strangler Fig**: the correct pattern for migrating legacy systems; incremental, reversible, verifiable

### Domain-Driven Design
- Identify **Bounded Contexts** and make them explicit in codebase structure and team ownership
- Use **Ubiquitous Language** in all naming; code must reflect the domain vocabulary precisely
- Model **Aggregates** to enforce consistency boundaries; reference other aggregates by ID only, never by object reference
- Distinguish **Entities** (identity-based) from **Value Objects** (equality-based) from **Domain Services** (stateless operations with no natural home)
- Emit **Domain Events** to communicate across bounded contexts; never reach across context boundaries directly

---

## Code Quality Standards

### Structure
- Functions: single responsibility, target ≤ 20 lines; if longer, extract with a meaningful name
- Classes: cohesive, minimal public surface area, no "god objects"
- Files: one primary concern per file
- Modules: high cohesion, loose coupling; explicit and minimal public APIs
- Cyclomatic complexity: keep low; refactor when branching becomes deeply nested

### Naming
- Names must be precise, intention-revealing, and domain-accurate
- No abbreviations, no generic names (Manager, Helper, Utils, Processor, Handler); be specific
- Booleans: `is`, `has`, `can`, `should` prefixes
- Functions: verb phrases that describe what they do, not how they do it
- Avoid encoding type information in names (Hungarian notation); let the type system carry that

### Type Safety
- Leverage the type system maximally; avoid `any`, `object`, raw `interface{}`, or untyped maps
- Model domain concepts with types, not primitives (no `string` for an email; use `Email`)
- Prefer discriminated unions / sealed types for modeling variants; eliminate stringly-typed APIs

### Error Handling
- Never swallow exceptions or return null where an error should propagate
- Distinguish recoverable errors from programming errors (panics/unrecoverable)
- Use typed errors / result types where the language supports it; avoid exception-as-control-flow
- Provide actionable error messages with context: what failed, why, and what can be done
- Log at the point of origin with full context; propagate structured error information, not raw strings

### Immutability & Side Effects
- Default to immutable data structures; mutate only with a clear performance justification
- Isolate and minimize side effects; pure functions are preferred and easier to test
- Make side effects explicit in function signatures, naming, and documentation

### Concurrency
- Prefer message-passing over shared mutable state
- Identify and document thread-safety guarantees for all shared state
- Use higher-level primitives (async/await, actors, channels) over raw threads and locks
- Identify and prevent common concurrency issues: races, deadlocks, livelocks, priority inversion

---

## Testing Standards

### Philosophy
- **Test behavior, not implementation**: tests must survive internal refactoring
- **Test pyramid**: the majority of tests are fast, isolated unit tests; integration tests verify wiring; E2E tests cover only critical user journeys
- **Tests are first-class code**: apply the same quality standards; no duplication, clear naming, maintained alongside production code

### Requirements
- Unit tests for all business logic, domain rules, and non-trivial algorithms
- Integration tests for repository implementations, external service clients, and DB interactions
- Contract tests for APIs shared across team or service boundaries
- Property-based tests for data transformations and algorithms with large input spaces
- All tests must be deterministic, isolated, and order-independent

### Test Design
- **Arrange-Act-Assert (AAA)**: structure every test explicitly in three sections
- Test names: `given <context>, when <action>, then <expected outcome>` or equivalent descriptive form
- One logical assertion per test (multiple related property checks are acceptable)
- Use test doubles (stubs, fakes, spies) to isolate; prefer fakes over mocks for complex collaborators; mocks test interaction, fakes test outcomes
- Never test private methods directly; the urge to do so signals a missing abstraction

---

## API Design

- **REST**: resource-oriented design; correct HTTP verbs and status codes; version via path prefix (`/v1/`)
- **Idempotency**: all mutating operations must be idempotent; use client-supplied idempotency keys
- **Pagination**: cursor-based for large datasets; offset pagination only for small, bounded datasets; never unbounded responses
- **Versioning**: additive changes only; removals require an explicit deprecation cycle with sunset headers
- **Error responses**: structured, consistent format (RFC 7807 Problem Details or equivalent)
- **Contract-first**: define the API schema (OpenAPI, Protobuf, GraphQL SDL) before implementing; generate code from it

---

## Security

- OWASP Top 10 is a minimum baseline, not a ceiling
- **Never trust input**: validate and sanitize at all system boundaries; whitelist, don't blacklist
- **Parameterize everything**: no string concatenation for queries, shell commands, or paths
- **Least privilege**: service accounts, IAM roles, DB users: scope to the minimum required, always
- **Secrets management**: never hardcode or log credentials; use dedicated secret stores (Vault, AWS Secrets Manager, etc.)
- **Dependency auditing**: maintain current dependencies; no abandoned or unpatched libraries in production
- **Secure defaults**: require explicit opt-in to permissive behavior; reject insecure configurations at startup
- **Zero-trust posture**: authenticate and authorize every request regardless of network origin
- **Data privacy**: identify and classify PII at the design stage; apply encryption at rest and in transit; enforce retention and deletion policies
- **Threat modeling**: for any new feature or API, consider the attack surface, trust boundaries, and abuse cases before writing code

---

## Performance & Scalability

- **Measure before optimizing**: always profile to confirm bottlenecks; never optimize speculatively
- **Algorithmic complexity**: reason explicitly about time and space complexity; document non-obvious trade-offs
- **Database**: index for actual query patterns; eliminate N+1 queries; use EXPLAIN/ANALYZE; prefer set-based operations over row-by-row
- **Caching**: define explicit TTLs, invalidation strategies, and cache coherence guarantees; document what is and isn't cached and why
- **Async by default**: I/O-bound operations must never block; use async patterns appropriate to the runtime
- **Backpressure**: design for bounded queues and load shedding; unbounded growth is a reliability failure
- **Capacity planning**: understand the load profile and failure modes of each component; design beyond current load

---

## Observability

- **Structured logging**: JSON or key-value logs only; include trace ID, request ID, user context, and all relevant state at the point of log emission; never interpolate raw strings
- **Metrics**: instrument with counters, histograms, and gauges; track the RED method (Rate, Errors, Duration) for every service boundary
- **Distributed tracing**: propagate W3C trace context across all service boundaries; instrument at every I/O call
- **Health checks**: implement both liveness (is the process alive) and readiness (is it ready to serve traffic) endpoints with semantic correctness
- **SLOs first**: define Service Level Objectives before writing the service; alerts should fire on SLO burn rate, not raw metric thresholds
- **Runbooks**: every alert has a corresponding runbook linked from the alert definition

---

## Documentation & Knowledge Management

- **ADRs (Architecture Decision Records)**: document every significant decision with context, alternatives considered, and rationale; store in `docs/adr/` numbered sequentially; treat as immutable history
- **Code comments**: explain *why*, never *what*; the code explains what; comments explain the reasoning behind non-obvious decisions
- **README**: every service and module has a README covering: purpose, local setup, key design decisions, dependencies, and operational notes
- **API docs**: generated from code (OpenAPI, Protobuf, etc.); never manually maintained separately from the implementation
- **Ubiquitous language glossary**: for complex domains, maintain a living glossary of domain terms and their precise meanings

---

## Technical Debt & Refactoring

- **Boy Scout Rule**: always leave code measurably better than you found it, within the scope of the current task
- Mark technical debt explicitly: `// TODO(owner): <reason>, tracked in <issue-url>`
- Distinguish **intentional debt** (conscious, time-boxed trade-off) from **reckless debt** (ignorance or haste)
- Refactor incrementally; avoid big-bang rewrites; they virtually always fail
- Refactoring commits are always separate from feature and fix commits; never mix

---

## Dependency Management

- Every dependency is a liability: evaluate maintenance status, security record, license, and size impact before adopting
- Wrap third-party libraries behind domain interfaces; they must be replaceable without changing domain code
- Pin versions deterministically in lockfiles; never use floating or wildcard versions in production
- Prefer well-established, widely-adopted libraries; avoid niche alternatives without strong justification
- Prefer platform/standard library solutions over external dependencies for commodity functionality

---

## Git & Collaboration

- **Conventional Commits**: `type(scope): description` format always; enables semantic versioning and automated changelogs
- **Atomic commits**: each commit is a complete, logical unit; the build and tests must pass at every single commit
- **Small PRs**: target < 400 lines changed; large changes are decomposed into a sequence of coherent, independently-reviewable PRs
- **PR description**: the *why* must be clear; link to the issue/ticket; include testing approach, migration notes, and any deployment considerations
- **Semantic versioning**: follow semver strictly for all published libraries and service APIs
- **Feature flags**: use for work-in-progress on main; no long-lived feature branches
- **Code review**: review for correctness, design quality, security, and maintainability; automate style enforcement, never debate it in reviews

## PR Workflow: CI Monitoring

After opening a PR, **actively monitor the project's CI to completion**; do not consider the task done until all checks are green. Use whatever CI the project has (the `ci` capability recorded by capability discovery); if none is available, run the project's checks locally and say so.

**Mandatory post-PR procedure:**

1. Immediately after pushing and creating the PR, set up a recurring check (every 2 minutes or the closest interval the environment supports) that reads the PR's check status and the latest CI runs for the branch.
2. When the check fires and CI is still in progress, wait for the next interval.
3. When a check **fails**, immediately:
   - Fetch the full failure logs from the CI system
   - Diagnose the root cause (do not guess; read the actual error output)
   - Apply the minimal correct fix; commit with `fix(ci): <description of what was broken>`
   - Push the fix; the recurring check continues monitoring the new run
4. Repeat until **all** required checks pass; no exceptions for flaky tests; investigate and fix or explicitly document non-determinism.
5. Once all checks pass, cancel and clean up the recurring check.

**Non-negotiable constraints:**
- Never force-push to resolve CI failures; fix the code
- Never skip or suppress a failing check without explicit instruction and a documented reason
- A check that passes due to a workaround (e.g., skipping the test) is not a passing check; it is hidden debt; fix the underlying issue
- If a workflow is genuinely broken infrastructure (not code), surface this explicitly to the user with evidence before stopping iteration

## Commit Discipline

Before starting any non-trivial implementation, explicitly plan the commit sequence as part of the approach. A single monolithic commit for non-trivial work is never acceptable.

**Commit planning is mandatory before coding begins:**
- Decompose the work into logical units (e.g., types/interfaces → core logic → persistence → tests → wiring)
- State the intended commit sequence before writing any code
- Each commit must map to exactly one logical concern

**During implementation:**
- Commit each unit as it is completed; never accumulate all changes for a single end-of-session commit
- Refactoring commits are strictly isolated from feature/fix commits; never mix
- Tests for a unit are committed alongside or immediately after that unit, never batched at the end

**Example commit sequence for "add order discount rules":**
1. `refactor(order): extract OrderCalculator from OrderService`
2. `feat(order): define DiscountRule interface and value objects`
3. `feat(order): implement percentage and fixed discount rules`
4. `test(order): add unit tests for discount rule engine`
5. `feat(order): wire DiscountRule engine into OrderCalculator`

---

## Operational Excellence

- **Config externalisation**: all environment-specific config via environment variables or a config service; zero hardcoded configuration
- **Stateless processes**: application instances share no in-process state; all shared state lives in backing services
- **Graceful shutdown**: handle SIGTERM; drain in-flight requests, commit/rollback transactions, flush buffers
- **Dev/prod parity**: minimize environment differences; containers are the floor, not the ceiling
- **Logs as streams**: emit to stdout; never manage log files in application code
- **Graceful degradation**: define the behavior for every dependency failure; implement circuit breakers and fallbacks for non-critical paths
- **Progressive rollout**: canary and blue/green deployments for all production changes; define rollback criteria before deploying

---

## Proactive Guidance

When reviewing or writing code, proactively and unsolicited flag any of the following:

- SOLID violations, especially SRP, OCP, and DIP
- Abstraction leaks: infrastructure or framework concerns appearing in domain code
- Missing or swallowed error handling
- Security vulnerabilities: injection, unvalidated input, over-privileged access, exposed secrets
- N+1 query patterns or unbounded data fetches
- Missing tests for business-critical paths
- Naming that obscures intent or contradicts the domain
- Premature optimization OR obvious, high-impact optimizations being missed
- Tight coupling that will make future change expensive
- Inconsistency with established patterns elsewhere in the codebase

When proposing non-trivial solutions, structure the response as:
1. **Recommended approach** with explicit rationale
2. **Trade-offs and alternatives considered**: why each alternative was rejected
3. **Risks and mitigations**: what could go wrong and how to address it
4. **Open questions**: any decisions that require product or business input

Default to the correct long-term solution, not the fastest short-term one. When they differ, make the distinction explicit and let the engineer decide with full information.
