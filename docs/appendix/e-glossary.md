# E. Glossary

**AsyncAPI**
: A specification format for event-driven APIs: channels (topics), the messages on them and their payload schemas. Integration QA checks
  message payloads against it; API Contract QA finds breaking changes in it.

**Audit record**
: `release-decision.json`: the verdict, every finding, every evidence file with its SHA-256, the policy's SHA-256, the plan, the commit and
  the time. Enough to show later why a release was allowed.

**Baseline**
: A reference recorded from the main branch that later runs are compared with: element fingerprints for healing (`baselines.json`), latency
  samples for performance, existing scanner findings for security. Committed to the repository.

**BOLA**
: Broken object level authorization (OWASP API1): a user can reach an object that belongs to someone else, typically by changing an id.

**Change-aware gating**
: Requiring the evidence a pull request's changes need, worked out from the files changed since the base branch and the policy's triggers.

**Closest message**
: In Integration QA, when no message matches an expectation, the message that came nearest and how it differed, so "never arrived" and
  "arrived wrong" are told apart.

**Consumer**
: A service or app that calls your API, listed in `.qa-mcp/consumers.yaml` with its criticality and the fields it reads or sends.

**Control request**
: In API Security QA, a request that should succeed (alice reading her own order) made before the attack request (bob reading it). If the
  control fails, the result is inconclusive, not passed.

**Dead-letter queue (DLQ)**
: A topic where a consumer sends messages it can't process, with the reason, instead of dropping them.

**Evidence**
: A report a person can check, produced by a tool: what was tested, how, and what happened. The input to the release gate.

**Evidence kind**
: One of `ui_heal`, `contract`, `api_tests`, `security`, `integration`, `perf`, `llm`, `junit`. Recognised from a report's content.

**Fingerprint**
: What a UI element looked like while its test passed (role, name, test id, id, classes, text…). Healing compares the changed page with it.

**Fixture**
: Test data created before a flow and removed after it, in a test database or through an API call.

**Flow**
: A YAML test of several steps: API calls, database checks, and in Integration QA, message and job steps.

**Guardrails**
: The rules that keep tools away from production and real data: refusing writes and load on production-like environments, protected topics,
  read-only database checks, masked secrets.

**Healing**
: Finding the element a broken locator meant after a UI change, and replacing the locator with a verified one. Applied only when confident,
  and kept only if the test then passes.

**Inconclusive**
: A result that couldn't prove anything either way. Always reported as such, never as a pass.

**MCP (Model Context Protocol)**
: An open standard for giving AI applications tools. An MCP server offers tools; an MCP client (such as Claude Code) lets a model call them.

**Needs a person** (`needs_human`)
: The verdict for uncertain cases: don't block, but a named approver must look before release.

**OWASP**
: The Open Worldwide Application Security Project. Its API Security Top 10 (2023) and Top 10 for LLM Applications (2025) are the
  categories API Security QA and LLM Assure test for.

**Policy**
: `.qa-mcp/release-policy.yaml`: required evidence, freshness, approvers, triggers and rule outcomes. Versioned like code.

**Review (ask before you build)**
: A deterministic check of a user story or plan that lists what a careful tester would ask before tests are generated.

**SARIF**
: The Static Analysis Results Interchange Format, written by most security scanners. API Security QA reads it.

**SLO**
: Service level objective: a target such as "p95 latency under 250 ms and under 1% errors" for an endpoint.

**Trigger**
: A file pattern that makes an evidence kind required when a pull request changes a matching file.

**Verdict**
: The gate's answer: ship, ship with conditions, needs a person, or block. The most severe outcome among all findings.
