---
type: document
title: "Choose a permission mode - Claude Code Docs"
resource: https://code.claude.com/docs/en/permission-modes
description: Findings from the retrieved public document.
source_sha256: c7e27cd4bfa4efe70d38b21608e9da85ac7f4701a01fc4e9b9ed528fcf8f4c19
reading_scope: Full extracted publisher body
reviewed_chunks: 8
---

## Extracted text segment 1

- In Claude Code, the permission mode controls which actions require a user prompt, while the Bash sandbox and other isolation boundaries control what those actions can access. [Primary source](https://code.claude.com/docs/en/permission-modes)
- Claude Code uses a separate classifier model to review actions covered by auto mode. [Primary source](https://code.claude.com/docs/en/permission-modes)

## Extracted text segment 2

- Claude Code’s Plan mode researches and proposes changes before editing source files. [Primary source](https://code.claude.com/docs/en/permission-modes)
- Claude Code’s acceptEdits mode automatically approves eligible file edits within the working directory or configured additional directories. [Primary source](https://code.claude.com/docs/en/permission-modes)

## Extracted text segment 3

- Claude Code auto mode uses a separate classifier to review actions before execution and block those it judges risky. [Primary source](https://code.claude.com/docs/en/permission-modes)
- When the server provides no safety verdict for an action submitted for review, Claude Code denies that action. [Primary source](https://code.claude.com/docs/en/permission-modes)

## Extracted text segment 4

- The source says Claude Code’s classifier rereads user-stated boundaries from the transcript during each check and uses them to block matching actions. [Primary source](https://code.claude.com/docs/en/permission-modes)
- The source says Claude Code pauses auto mode and resumes prompting after three consecutive blocks or 20 total blocks. [Primary source](https://code.claude.com/docs/en/permission-modes)

## Extracted text segment 5

- Claude Code’s auto mode applies permission checks in a fixed order and uses the first matching step. [Primary source](https://code.claude.com/docs/en/permission-modes)
- Before a subagent starts, Claude Code’s classifier reviews the delegated task description and can block the launch. [Primary source](https://code.claude.com/docs/en/permission-modes)

## Extracted text segment 6

- Claude Code blocks bypassPermissions mode in restricted sessions. [Primary source](https://code.claude.com/docs/en/permission-modes)
- Claude Code applies permission-mode-specific write rules to paths that hold repository state and its own configuration. [Primary source](https://code.claude.com/docs/en/permission-modes)

## Extracted text segment 7

- Claude Code treats recursive deletions targeting certain mounted-drive paths on macOS, Linux, and WSL as critical-path removals. [Primary source](https://code.claude.com/docs/en/permission-modes)
- The source says that, starting with Claude Code v2.1.281, terminal prompts for critical-path deletions in auto and bypassPermissions modes give users two minutes to respond before Claude Code denies the command. [Primary source](https://code.claude.com/docs/en/permission-modes)

## Extracted text segment 8

- When the PowerShell tool is enabled, Claude Code blocks Remove-Item on system paths in every permission mode. [Primary source](https://code.claude.com/docs/en/permission-modes)
- The system-path safeguard for cmd deletion commands requires Claude Code v2.1.283 or later. [Primary source](https://code.claude.com/docs/en/permission-modes)
