---
type: document
title: "How Claude remembers your project - Claude Code Docs"
resource: https://code.claude.com/docs/en/memory
description: Findings from the retrieved public document.
source_sha256: 2c316a4eaeb0dbf413ea058ee7f1e2a3ca4088434d6286be00ac7fad159f9023
reading_scope: Full extracted publisher body
reviewed_chunks: 4
---

## Extracted text segment 1

- CLAUDE.md provides persistent instructions for a project, a personal workflow, or an organization. [Primary source](https://code.claude.com/docs/en/memory)
- Claude Code shares a repository’s auto memory across its worktrees. [Primary source](https://code.claude.com/docs/en/memory)

## Extracted text segment 2

- Claude Code uses glob patterns in a rule’s YAML frontmatter to scope the rule to matching files. [Primary source](https://code.claude.com/docs/en/memory)
- Claude Code discovers Markdown rule files recursively within the project’s .claude/rules/ directory. [Primary source](https://code.claude.com/docs/en/memory)

## Extracted text segment 3

- Claude Code can load both project instruction files in each directory, reading CLAUDE.md before AGENTS.md. [Primary source](https://code.claude.com/docs/en/memory)
- Claude Code shares one auto memory directory across all worktrees and subdirectories of the same Git repository. [Primary source](https://code.claude.com/docs/en/memory)

## Extracted text segment 4

- Claude Code delivers CLAUDE.md content in a user message after the system prompt. [Primary source](https://code.claude.com/docs/en/memory)
- After compaction, Claude Code rereads the project-root CLAUDE.md from disk and adds its contents back to the session. [Primary source](https://code.claude.com/docs/en/memory)
