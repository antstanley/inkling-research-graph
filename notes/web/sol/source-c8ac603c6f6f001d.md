---
type: document
title: "GitHub - QuintinShaw/pi-dynamic-workflows: Claude Code–style dynamic workflows for Pi: code-mode subagents with real model routing, journaled resume, git-worktree isolation, cost a"
resource: https://github.com/QuintinShaw/pi-dynamic-workflows
description: Findings from the retrieved public document.
source_sha256: 31717e0d937781a1a5baddf22576093ecad822f3ed01c2064707bab8906751c0
reading_scope: Full extracted publisher body
reviewed_chunks: 4
---

## Extracted text segment 1

- The documentation states that a single JavaScript workflow supports up to 16 concurrent subagents and 1,000 subagents in total. [Primary source](https://github.com/QuintinShaw/pi-dynamic-workflows)
- The workflow records completed subagent calls so their results can be reused after an interruption. [Primary source](https://github.com/QuintinShaw/pi-dynamic-workflows)

## Extracted text segment 2

- Parallel agent calls run concurrently and return results in the original input order. [Primary source](https://github.com/QuintinShaw/pi-dynamic-workflows)
- Token spending accumulates across pauses and resumes within the same workflow run. [Primary source](https://github.com/QuintinShaw/pi-dynamic-workflows)

## Extracted text segment 3

- Workflow run storage pairs a versioned JSON index with an append-only event log. Replay reads only the bytes committed by the index. [Primary source](https://github.com/QuintinShaw/pi-dynamic-workflows)
- After a process restart, the workflow manager uses its durable journal to recover interrupted runs in a paused state so they can be resumed. [Primary source](https://github.com/QuintinShaw/pi-dynamic-workflows)

## Extracted text segment 4

- Dynamic Workflows lets a pre-spawn policy keep the resolved model, select a different model, or reject the spawn. [Primary source](https://github.com/QuintinShaw/pi-dynamic-workflows)
- The manual comprehension harness records prompts, versions, generated workflows, provider token usage, and failure details in each JSON run. [Primary source](https://github.com/QuintinShaw/pi-dynamic-workflows)
