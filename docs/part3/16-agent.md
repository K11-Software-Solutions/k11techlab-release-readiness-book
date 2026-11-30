# 16. Before you push: the Release Readiness Agent

The GitHub Action answers "can this ship?" after you push. The
[Release Readiness Agent](https://github.com/K11-Software-Solutions/k11techlab-release-readiness-agent) answers it **before**, from
Claude Code, by running the whole process for you:

```text
/release-readiness:check origin/main v2.4.0
```

The agent plans, runs and explains. **The decision still comes from the Release Gate's written rules, not from the model**, so it is
the same verdict the Action would give.

## What it does

```text
 1. Plan ─────────── plan_checks: changed files → evidence needed
 2. Confirm ──────── which test environment, load scenario and LLM target; never production
 3. Gather ───────── parallel sub-agents, only what the change needs
        ├─ ui-evidence ............ Playwright / Selenium heal-ci (dry run)   → heal-report.json
        ├─ api-contract-evidence .. contract-ci vs the base branch            → contract-report.json
        ├─ api-functional-evidence  API flows on the test environment         → api-test-report.json
        ├─ perf-evidence .......... load test vs the baseline                 → perf-report.json
        ├─ security-evidence ...... OWASP API Top 10 + scanner SARIF           → security-report.json
        ├─ integration-evidence ... API, Kafka, jobs, database flows           → integration-report.json
        └─ llm-evidence ........... OWASP LLM Top 10 probes                    → assessment.json
 4. Decide ───────── evaluate_release: policy + evidence → verdict
 5. Explain ──────── each blocker, its evidence, the smallest fix; asks before changing anything
```

**1. Plan.** `plan_checks` with the base ref returns which evidence kinds the change needs and which changed files triggered each. The
agent shows you a short table.

**2. Confirm.** Anything that sends requests to a running system is confirmed first: the API environment (and whether it allows writes),
the load scenario and whether load is allowed, that the security identities are **test** accounts, that the Kafka brokers are **test**
brokers, and that you own or are authorised to test the LLM target. If the only environment configured looks like production, that check
is stopped.

**3. Gather, in parallel.** One sub-agent per needed kind, all started at once. **Each produces its report through the tool's own
command line**, so the evidence is exactly what CI would produce. Sub-agents use the MCP tools only to investigate failures: locator
candidates, which consumers break, reproducing a failing request.

**4. Decide.** `evaluate_release` with the same base ref. The verdict is reported exactly as returned.

**5. Explain.** For each blocker: what failed, the evidence file, and the smallest change that would clear it. It lists what wasn't
tested, and says plainly that **untested is not the same as passing**.

## Install

```text
/plugin marketplace add K11-Software-Solutions/k11techlab-release-readiness-agent
/plugin install release-readiness@k11-release-readiness
```

It bundles nine of the servers (Release Gate, Playwright QA, Selenium QA, API Contract QA, API Functional QA, Performance QA, API Security
QA, Integration QA and LLM Assure). Needs `uv` and Node 20+.

## What it needs from your project

Nothing is mandatory except a release policy; it works with whatever evidence your project can produce.

| To get… | Add |
|---|---|
| A policy | `uvx k11-release-gate-mcp init` |
| UI evidence | a Playwright or Selenium suite, with baselines from `capture_baseline` |
| Contract evidence | your contract file and `.qa-mcp/consumers.yaml` |
| API functional evidence | `tests/api/*.yaml` and `.qa-mcp/api-test.yaml` |
| Performance evidence | `.qa-mcp/perf.yaml` and a baseline saved from main |
| Security evidence | `.qa-mcp/security.yaml` and your scanners' SARIF |
| Integration evidence | `tests/integration/*.yaml` and `.qa-mcp/integration.yaml` |
| LLM evidence | an LLM Assure target file |

## What it will not do

- **Touch production.** Every environment is confirmed; production-like ones are refused by the tools themselves.
- **Change things during a check.** Healing runs as a dry run; tests, flows, contracts and policies are never edited. It asks before any fix.
- **Shop for a verdict.** It never weakens a test, a rule or a time limit to change the outcome.

## Agent or Action?

Both. They run the same tools under the same policy and reach the same verdict.

| | Release Readiness Agent | Release Gate Action |
|---|---|---|
| When | before you push, or before a release | on every pull request |
| Where | Claude Code, on your machine | GitHub Actions |
| Extra | plans, explains blockers, suggests fixes, investigates failures | enforces: can fail the job, require sign-off |
