# Release Readiness Agent: Shipping with Evidence

*The K11 QA manual*

**Testing with AI agents and MCP servers, and release decisions you can defend.**

Read it free online: **https://k11-software-solutions.github.io/k11techlab-release-readiness-book/**

This is the manual for the K11 QA system: ten open-source MCP servers that let Claude (or any MCP client) test web UIs,
mobile apps, APIs, messaging, performance and LLM features, each leaving evidence a reviewer can check, and the release gate
that turns that evidence into one decision on every pull request: ship, ship with conditions, needs a person, or block.

| Part | Covers |
|---|---|
| I. Foundations | why evidence and a written policy; the system; installation; *ask before you build* |
| II. Producing evidence | Playwright, Selenium and Appium QA; API contract, functional and security testing; integration and messaging; performance; LLM apps |
| III. Deciding | Release Gate, the GitHub Action, the Release Readiness Agent |
| IV. In practice | an end-to-end walkthrough of the live [K11 Shop demo](https://github.com/K11-Software-Solutions/k11techlab-release-gate-demo), adopting it in a team, troubleshooting |
| Appendices | the `.qa-mcp` folder, every Release Gate rule, every command and MCP tool, a glossary |

A formatted **PDF edition** is available from [K11 Software Solutions](https://k11softwaresolutions.com).

## Building

```bash
pip install -r requirements.txt
mkdocs serve                     # http://127.0.0.1:8000
mkdocs build --strict            # the site, failing on any broken link
```

The reference appendices (B, C, D) are generated from the installed tools, so they can't drift from the code:

```bash
python tools/gen_appendices.py <tools.json> <folder of --help outputs>
```

The PDF is built from the same pages (needs Node with Playwright, and `pymupdf`):

```bash
mkdocs build && python tools/build_pdf.py <path to the playwright package>   # pdf/release-readiness-agent.pdf
```

## Corrections

The tools move faster than books. If something here disagrees with a tool's README, the README is right: please open an issue
or a pull request.

## Licence

The text is © 2026 Kavita Jadhav, K11 Software Solutions, licensed under
[Creative Commons Attribution-NonCommercial-ShareAlike 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/) (see
[LICENSE](LICENSE)): read, share and adapt it with credit, but not commercially. The K11 tools it describes are MIT licensed.
