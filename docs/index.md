# Release Readiness Agent

## Shipping with Evidence

**The K11 QA manual: testing with AI agents and MCP servers, and release decisions you can defend.**

*Kavita Jadhav · K11 Software Solutions · First edition, November 2026*

---

Every team ships with some idea of whether a release is safe. Usually that idea lives in someone's head, assembled under
deadline pressure from five dashboards and a feeling. This book is about replacing the feeling with **evidence**, and the
head with a **written policy**.

It is the manual for the K11 QA system: ten open-source tools that let Claude (or any AI agent that speaks the Model Context
Protocol) test your web UI, mobile app, APIs, messaging, performance and LLM features, each leaving evidence a reviewer
can check; and a release gate that turns that evidence into one decision on every pull request.

## Who this book is for

- **QA engineers and SDETs** who want AI agents to do real testing work, not write plausible-looking tests that pass for the wrong reasons.
- **Developers** who want to know, before merging, what their change breaks and for whom.
- **Engineering and release managers** who need release decisions that are consistent, explainable and auditable.

You need to be comfortable with a terminal, Git and your own test framework. You don't need to know MCP: Chapter 2 explains it.

## How to read it

| If you want to… | Read |
|---|---|
| Understand the idea | Chapter 1, then Chapter 14 |
| Get a gate running on your pull requests today | Chapters 3 and 15 (start with just your JUnit results) |
| Add one kind of testing | The Part II chapter for it, then Chapter 14 to make its evidence count |
| See everything working together | Chapter 17, the K11 Shop walkthrough, alongside the [live demo](https://github.com/K11-Software-Solutions/k11techlab-release-gate-demo) |
| Roll it out across teams | Chapter 18 |
| Look something up | The appendices |

## The tools in this edition

| Tool | Version | Chapter |
|---|---|---|
| [k11 Playwright QA](https://github.com/K11-Software-Solutions/k11techlab-playwright-qa-mcp) | 0.4.2 | 5 |
| [k11 Selenium QA](https://github.com/K11-Software-Solutions/k11techlab-selenium-qa-mcp) | 0.3.1 | 6 |
| [k11 Appium QA](https://github.com/K11-Software-Solutions/k11techlab-appium-qa-mcp) | 0.1.0 | 7 |
| [k11 API Contract QA](https://github.com/K11-Software-Solutions/k11techlab-api-contract-qa-mcp) | 0.1.1 | 8 |
| [k11 API Functional QA](https://github.com/K11-Software-Solutions/k11techlab-api-functional-qa-mcp) | 0.2.2 | 9 |
| [k11 API Security QA](https://github.com/K11-Software-Solutions/k11techlab-api-security-qa-mcp) | 0.1.0 | 10 |
| [k11 Integration QA](https://github.com/K11-Software-Solutions/k11techlab-integration-qa-mcp) | 0.2.0 | 11 |
| [k11 Performance QA](https://github.com/K11-Software-Solutions/k11techlab-performance-qa-mcp) | 0.2.0 | 12 |
| [LLM Assure](https://github.com/K11-Software-Solutions/k11techlab-llm-assurance-toolkit) | 0.1.0 | 13 |
| [k11 Release Gate](https://github.com/K11-Software-Solutions/k11techlab-release-gate-mcp) | 0.4.0 | 14 |
| [k11 Release Gate Action](https://github.com/marketplace/actions/k11-release-gate) | v1.0.0 | 15 |
| [Release Readiness Agent](https://github.com/K11-Software-Solutions/k11techlab-release-readiness-agent) | 0.3.0 | 16 |

The tools move faster than books. Where a tool's README and this book disagree, the README is right, and a correction to
this book is welcome as a pull request.

## About the author

Kavita Jadhav is a quality engineer and the founder of K11 Software Solutions. Her research on autonomous CI/CD quality
assurance and risk-proportionate human-in-the-loop control (IJECS, 2026) is the basis of the release gate described here.

## Licence

This book is licensed under [Creative Commons Attribution-NonCommercial-ShareAlike 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/):
read it, share it and adapt it with credit, but not commercially. The tools it describes are MIT licensed.
A formatted PDF edition is available from K11 Software Solutions.
