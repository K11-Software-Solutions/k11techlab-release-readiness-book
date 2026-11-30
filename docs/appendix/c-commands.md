# C. Command reference

Each tool's command-line help, exactly as the installed version prints it. With no arguments, every tool starts
its MCP server on standard input/output; that is what MCP clients run.

*Generated from the installed packages by `tools/gen_appendices.py`.*

## k11 Playwright QA

```text
k11-playwright-qa-mcp 0.4.2
Usage:
  k11-playwright-qa-mcp                    start the MCP server on stdio
  k11-playwright-qa-mcp install-browsers   install the Chromium build this tool needs
  k11-playwright-qa-mcp heal-ci [options]  heal broken locators and write an audit report
  k11-playwright-qa-mcp --version
heal-ci options:
  --apply                 edit spec files (default: dry run, report only)
  --min-confidence <n>    only apply heals at or above this confidence (default 0.7)
  --config <file>         heal config (default .qa-mcp/heal.config.json)
  --report-dir <dir>      where to write heal-report.md/.json (default .qa-mcp/heal-report)
  --no-verify             skip re-running healed specs (not recommended)
Environment:
  QA_MCP_ROOT     project folder (default: current directory)
  QA_MCP_HEADED   set to 1 to show the browser
```

## k11 Selenium QA

```text
k11-selenium-qa-mcp 0.3.1
Usage:
  k11-selenium-qa-mcp                    start the MCP server on stdio
  k11-selenium-qa-mcp heal-ci [options]  heal broken locators and write an audit report
  k11-selenium-qa-mcp --version
heal-ci options:
  --apply                 edit the source (default: dry run, report only)
  --min-confidence N      0..1, default 0.7
  --config PATH           default .qa-mcp/heal.config.json
  --report-dir PATH       default .qa-mcp/heal-report
  --no-verify             do not re-run healed tests (not recommended)
The project is QA_MCP_ROOT or the current directory.
```

## k11 Appium QA

```text
k11-appium-qa-mcp 0.1.0
Usage:
  k11-appium-qa-mcp                    start the MCP server on stdio
  k11-appium-qa-mcp heal-ci [opts]     run the pytest + Appium suite, heal broken locators, report
  k11-appium-qa-mcp inspect FILE.xml   list a saved screen's elements with verified locators
  k11-appium-qa-mcp --version
heal-ci options:
  --apply                 write confident changes (default: dry run, suggestions only)
  --min-confidence 0.7    threshold for automatic changes
  --no-verify             don't re-run healed tests (not recommended)
  --report-dir PATH       default .qa-mcp/heal-report
  --fail-on LEVEL         unresolved (default: exit 1 if anything needs a person) | never
The project is QA_MCP_ROOT or the current directory.
```

## k11 API Contract QA

```text
k11-api-contract-qa-mcp 0.1.1
Usage:
  k11-api-contract-qa-mcp                         start the MCP server on stdio
  k11-api-contract-qa-mcp contract-ci [options]   check an API change and write an audit report
  k11-api-contract-qa-mcp --version
contract-ci options:
  --spec PATH          the OpenAPI file in this branch (required)
  --base REF           git ref to compare with (default origin/main)
  --base-spec SPEC     compare with this file or <ref>:<path> instead of --base
  --consumers PATH     default .qa-mcp/consumers.yaml
  --fail-on LEVEL      breaking (default) | needs-human | any-breaking | never
  --report-dir PATH    default .qa-mcp/contract-report
The project is QA_MCP_ROOT or the current directory.
```

## k11 API Functional QA

```text
k11-api-functional-qa-mcp 0.2.2
Usage:
  k11-api-functional-qa-mcp                      start the MCP server on stdio
  k11-api-functional-qa-mcp run [paths] [opts]   run API test flows and write reports
  k11-api-functional-qa-mcp --version
run options:
  --env NAME           environment from .qa-mcp/api-test.yaml (default: default_environment)
  --tag TAG            only flows with this tag (repeatable)
  --report-dir PATH    default .qa-mcp/api-test-report
  --fail-on LEVEL      any (default: fail on failed, blocked or error) | failed | never
The project is QA_MCP_ROOT or the current directory.
```

## k11 API Security QA

```text
k11-api-security-qa-mcp 0.1.0
Usage:
  k11-api-security-qa-mcp                  start the MCP server on stdio
  k11-api-security-qa-mcp run [opts]       OWASP API Top 10 tests + scanner results, write the report
  k11-api-security-qa-mcp baseline         save current scanner findings as the baseline (do this on main)
  k11-api-security-qa-mcp init             write a starter .qa-mcp/security.yaml
  k11-api-security-qa-mcp --version
run options:
  --env NAME              environment from .qa-mcp/api-test.yaml (production-like names are refused)
  --checks a,b            auth, bola, bfla, mass_assignment, data_exposure, headers, errors, rate_limit
  --no-api / --no-scanners
  --report-dir PATH       default .qa-mcp/security-report
  --fail-on LEVEL         high (default: critical or high) | critical | medium | never
The project is QA_MCP_ROOT or the current directory.
```

## k11 Integration QA

```text
k11-integration-qa-mcp 0.2.0
Usage:
  k11-integration-qa-mcp                   start the MCP server on stdio
  k11-integration-qa-mcp run [opts] [paths]  run flows (default tests/integration/), write the report
  k11-integration-qa-mcp init              write a starter .qa-mcp/integration.yaml and an example flow
  k11-integration-qa-mcp --version
run options:
  --env NAME            environment from .qa-mcp/api-test.yaml
  --tags a,b            only flows with one of these tags
  --report-dir PATH     default .qa-mcp/integration-report
  --fail-on never       exit 0 even when flows fail (the Release Gate reads the report)
The project is QA_MCP_ROOT or the current directory.
```

## k11 Performance QA

```text
k11-performance-qa-mcp 0.2.0
Usage:
  k11-performance-qa-mcp                     start the MCP server on stdio
  k11-performance-qa-mcp run [opts]          run a load test, compare with the baseline, write reports
  k11-performance-qa-mcp baseline [opts]     run a load test and save it as the baseline (do this on main)
  k11-performance-qa-mcp baseline --from-last-run   save the last completed run as the baseline
  k11-performance-qa-mcp import FILE.jtl     analyse JMeter results (CSV or XML) like a run: SLOs, baseline, report
  k11-performance-qa-mcp init                write a starter .qa-mcp/perf.yaml
  k11-performance-qa-mcp --version
run / baseline options:
  --scenario NAME      scenario from .qa-mcp/perf.yaml (default: default, or every flow in tests/api)
  --env NAME           environment from .qa-mcp/api-test.yaml
  --vus N  --duration 30s  --ramp-up 5s  --max-rps N   override the profile (still capped by guardrails)
  --engine NAME        auto (default) | k6 | builtin
  --no-compare         don't compare with the baseline
  --report-dir PATH    default .qa-mcp/perf-report
  --fail-on LEVEL      any (default) | slo (SLOs, 5xx, aborted) | regression (regressions, aborted) | never
import options: --scenario (default jmeter), --env, --no-compare, --save-baseline, --report-dir, --fail-on
The project is QA_MCP_ROOT or the current directory.
```

## LLM Assure

`k11-llm-assure-mcp` starts the MCP server. The command line for assessments is `llm-assure` (Chapter 13):

```text
llm-assure init target.yaml
llm-assure run -t target.yaml [-s SUITE] [--tag TAG] [--judge] [--fail-on critical|high|medium|low|none] [-o DIR]
llm-assure suites -v
llm-assure adaptive -t target.yaml --budget N --runs N [--cold] -o DIR
```

## k11 Release Gate

```text
k11-release-gate-mcp 0.4.0
Usage:
  k11-release-gate-mcp                         start the MCP server on stdio
  k11-release-gate-mcp evaluate [options]      decide: ship | ship_with_conditions | needs_human | block
  k11-release-gate-mcp plan --base REF         which evidence this change needs (files changed since REF)
  k11-release-gate-mcp rules                   list every rule and its outcome under the policy
  k11-release-gate-mcp init                    write a starter .qa-mcp/release-policy.yaml
  k11-release-gate-mcp --version
evaluate options:
  --label TEXT       release name or version shown in the report (e.g. v2.4.0)
  --policy PATH      default .qa-mcp/release-policy.yaml (built-in defaults if missing)
  --base REF         also require evidence triggered by the files changed since REF (e.g. origin/main)
  --report-dir PATH  default .qa-mcp/release-gate
  --fail-on LEVEL    block (default) | needs-human | conditions | never
The project is QA_MCP_ROOT or the current directory.
```

