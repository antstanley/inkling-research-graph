---
type: document
title: "Command Reference - MCPJam Inspector"
resource: https://docs.mcpjam.com/cli/reference
description: Findings from the retrieved public document.
source_sha256: c0889900fb369fcc62823a591a3f78657795a0b8db5352ce595e94f9a4437fed
reading_scope: Full extracted publisher body
reviewed_chunks: 11
---

## Extracted text segment 1

- The mcpjam CLI reference documents connection flags shared by all server commands, alongside options specific to each command. [Primary source](https://docs.mcpjam.com/cli/reference)
- The reference defines _durationMs in object-shaped tool results as the wall-clock duration of the tool call itself, excluding connection setup and the host visibility probe. [Primary source](https://docs.mcpjam.com/cli/reference)

## Extracted text segment 2

- The event streaming command writes one NDJSON journal entry per line to stdout. [Primary source](https://docs.mcpjam.com/cli/reference)
- The event conformance command uses the selected profile to determine which requirements to check. [Primary source](https://docs.mcpjam.com/cli/reference)

## Extracted text segment 3

- MCPJam runs the Protocol, Apps, and Tasks conformance suites together by default and returns a single score. [Primary source](https://docs.mcpjam.com/cli/reference)
- MCPJam’s compatibility check reports a verdict for each AI host, findings that explain those verdicts, and an overall count. [Primary source](https://docs.mcpjam.com/cli/reference)

## Extracted text segment 4

- MCPJam reuses the same unnamed environment when a composed stack has identical content. [Primary source](https://docs.mcpjam.com/cli/reference)
- An MCPJam server revision captures the server’s tools and reported server information whenever they change. [Primary source](https://docs.mcpjam.com/cli/reference)

## Extracted text segment 5

- MCPJam checks MCP servers locally against a user-supplied URL and prints the results to standard output. [Primary source](https://docs.mcpjam.com/cli/reference)
- MCPJam reports a hosted readiness run’s completion status, overall grade, and whether the optional model pass ran as separate fields. [Primary source](https://docs.mcpjam.com/cli/reference)

## Extracted text segment 6

- Composing the same evaluation stack twice reuses a single content-addressed environment. [Primary source](https://docs.mcpjam.com/cli/reference)
- File-based evaluation runs launch only enabled cases. Disabled cases retain their result history and can be re-enabled later. [Primary source](https://docs.mcpjam.com/cli/reference)

## Extracted text segment 7

- Each evaluation run records the target environment and the exact configuration revision it used. [Primary source](https://docs.mcpjam.com/cli/reference)
- Judge backtesting applies a draft rubric to recorded evidence while preserving the original run verdict. [Primary source](https://docs.mcpjam.com/cli/reference)

## Extracted text segment 8

- Stage analytics counts each trial once in each funnel stage, so adding stage totals counts the same trials multiple times. [Primary source](https://docs.mcpjam.com/cli/reference)
- The eval gate returns exit code 3 for incomplete import evidence before computing a verdict or considering a waiver. [Primary source](https://docs.mcpjam.com/cli/reference)

## Extracted text segment 9

- The eval suite validator checks local files offline by default. An explicit project flag adds live checks of deterministic tool references. [Primary source](https://docs.mcpjam.com/cli/reference)
- The export command writes a hosted eval suite to a local file only if the suite can be represented losslessly. [Primary source](https://docs.mcpjam.com/cli/reference)

## Extracted text segment 10

- Suite-wide accuracy uses one rate for the entire run, while per-case grading evaluates each case against its own iteration pass rate. [Primary source](https://docs.mcpjam.com/cli/reference)
- A suite’s settings history lists committed edits newest first and records who made each edit, which fields changed, the edit note, and how many runs used that revision. [Primary source](https://docs.mcpjam.com/cli/reference)

## Extracted text segment 11

- The CLI replays a completed turn when a retry uses the same idempotency key, avoiding a second model execution and charge. [Primary source](https://docs.mcpjam.com/cli/reference)
- The CLI uses absolute message positions to link execution spans to the corresponding messages in a session transcript. [Primary source](https://docs.mcpjam.com/cli/reference)
