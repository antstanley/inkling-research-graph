---
type: document
title: "Let Claude coordinate ongoing work with Projects - Claude Code Docs"
resource: https://code.claude.com/docs/en/claude-projects
description: Findings from the retrieved public document.
source_sha256: 998a092de52ca67dbafbc6eb0e492056dd637289360c13acfac6db834a154aa5
reading_scope: Full extracted publisher body
reviewed_chunks: 4
---

## Extracted text segment 1

- Claude Projects uses one ongoing conversation to coordinate related tasks across threads that can run in parallel. [Primary source](https://code.claude.com/docs/en/claude-projects)
- Each project thread runs in a separate session with its own context window and reports back to the project conversation when its task finishes. [Primary source](https://code.claude.com/docs/en/claude-projects)

## Extracted text segment 2

- Claude splits unrelated tasks submitted in a single project message into separate threads. [Primary source](https://code.claude.com/docs/en/claude-projects)
- By default, Claude cloud threads that change code create a new branch from the repository’s default branch. [Primary source](https://code.claude.com/docs/en/claude-projects)

## Extracted text segment 3

- Each Claude cloud thread reads the project memory index at startup and opens additional memory files as needed. [Primary source](https://code.claude.com/docs/en/claude-projects)
- The project’s cloud environment controls which domains cloud threads can reach and which environment variables they receive. [Primary source](https://code.claude.com/docs/en/claude-projects)

## Extracted text segment 4

- The documentation states that Claude Code enforces a daily limit of 500 new threads across a user’s projects. [Primary source](https://code.claude.com/docs/en/claude-projects)
- Claude starts and tracks sessions within a project, and each session begins with the same instructions. [Primary source](https://code.claude.com/docs/en/claude-projects)
