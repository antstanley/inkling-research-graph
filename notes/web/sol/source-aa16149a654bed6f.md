---
type: document
title: "Environment variables - Claude Code Docs"
resource: https://code.claude.com/docs/en/env-vars
description: Findings from the retrieved public document.
source_sha256: 860780d3f11afcc39e4331f07b02084752f866abfaa0b5f2e1dbf9e0efcb7483
reading_scope: Full extracted publisher body
reviewed_chunks: 11
---

## Extracted text segment 1

- Claude Code reads environment variables inherited from the shell at startup, so shell changes take effect on the next launch. [Primary source](https://code.claude.com/docs/en/env-vars)
- Claude Code accepts scientific notation and digit separators in numeric environment variables unless the variable requires plain digits. [Primary source](https://code.claude.com/docs/en/env-vars)

## Extracted text segment 2

- The documentation says Claude Code’s screen-reader mode renders output as flat text and removes decorative borders and animations. [Primary source](https://code.claude.com/docs/en/env-vars)
- The documentation says API_TIMEOUT_MS controls how long each API request attempt can wait for response headers. [Primary source](https://code.claude.com/docs/en/env-vars)

## Extracted text segment 3

- Claude Code’s auto-compact window sets the context token threshold that triggers compaction. [Primary source](https://code.claude.com/docs/en/env-vars)
- Claude Code automatically connects to a supported IDE when launched from its integrated terminal. [Primary source](https://code.claude.com/docs/en/env-vars)

## Extracted text segment 4

- Claude Code can disable automatic terminal title updates and skip the background model request that generates session titles. [Primary source](https://code.claude.com/docs/en/env-vars)
- Claude Code can disable click, drag, and hover handling in fullscreen mode while preserving mouse-wheel scrolling. [Primary source](https://code.claude.com/docs/en/env-vars)

## Extracted text segment 5

- Claude Code can disable virtual scrolling in fullscreen mode so that every message in the transcript is rendered. [Primary source](https://code.claude.com/docs/en/env-vars)
- Claude Code can refresh its plugin state between turns in a non-interactive session after a background plugin installation finishes. [Primary source](https://code.claude.com/docs/en/env-vars)

## Extracted text segment 6

- Claude Code can hide the working directory from its startup logo, helping keep the operating system username private during screen sharing or recording. [Primary source](https://code.claude.com/docs/en/env-vars)
- Claude Code can abort an MCP tool call when its server sends neither a response nor a progress notification within the idle timeout. [Primary source](https://code.claude.com/docs/en/env-vars)

## Extracted text segment 7

- Claude Code registers plugin marketplaces from seed directories at startup and uses plugins already cached there. [Primary source](https://code.claude.com/docs/en/env-vars)
- Claude Code lets users set the prompt cache lifetime for the main conversation to five minutes or one hour. [Primary source](https://code.claude.com/docs/en/env-vars)

## Extracted text segment 8

- Claude Code uses the SessionEnd time budget as the timeout for hooks that have no timeout of their own. [Primary source](https://code.claude.com/docs/en/env-vars)
- Claude Code continues without plugins and logs an error if synchronous plugin installation exceeds its configured timeout. [Primary source](https://code.claude.com/docs/en/env-vars)

## Extracted text segment 9

- With local transcript cleanup enabled, Claude Code discards history from before a compaction if the transcript exceeds 5 MB. The documentation says a resumed session still restores the same conversation. [Primary source](https://code.claude.com/docs/en/env-vars)
- Claude Code documents a default workflow concurrency limit of 16 agents, with a lower limit when fewer CPUs are available. [Primary source](https://code.claude.com/docs/en/env-vars)

## Extracted text segment 10

- By default, Claude Code connects to MCP servers in the background during startup and makes their tools available as each server finishes connecting. [Primary source](https://code.claude.com/docs/en/env-vars)
- The documentation says Claude Code warns when MCP tool output exceeds 10,000 tokens. [Primary source](https://code.claude.com/docs/en/env-vars)

## Extracted text segment 11

- Claude Code redacts user prompts by default in OpenTelemetry traces and logs. An opt-in setting includes the prompt text. [Primary source](https://code.claude.com/docs/en/env-vars)
- Claude Code saves fetched feature flags locally, so a newly enabled feature can become available the next time Claude Code starts on that machine. [Primary source](https://code.claude.com/docs/en/env-vars)
