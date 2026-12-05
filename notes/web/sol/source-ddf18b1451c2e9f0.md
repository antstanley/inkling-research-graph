---
type: document
title: "Plugin manifest reference - Claude Code Docs"
resource: https://code.claude.com/docs/en/plugins/manifest-reference
description: Findings from the retrieved public document.
source_sha256: 26ecf4495298698f42e4a6336cf6346fa2e37b80c72adb3941a764e9f25767d1
reading_scope: Full extracted publisher body
reviewed_chunks: 3
---

## Extracted text segment 1

- When a plugin has no manifest, Claude Code discovers and loads components from the standard directory layout. [Primary source](https://code.claude.com/docs/en/plugins/manifest-reference)
- The plugin validator warns about unknown top-level manifest fields, which Claude Code removes when loading the plugin. [Primary source](https://code.claude.com/docs/en/plugins/manifest-reference)

## Extracted text segment 2

- Claude Code requires each plugin component path to resolve within the plugin root and point to an existing file or directory. [Primary source](https://code.claude.com/docs/en/plugins/manifest-reference)
- Claude Code loads the plugin root's MCP configuration first, then applies manifest entries in order. A later entry with the same server name replaces the earlier one. [Primary source](https://code.claude.com/docs/en/plugins/manifest-reference)

## Extracted text segment 3

- A Claude Code plugin declares its message channels in the manifest and binds each channel to one of its MCP servers. [Primary source](https://code.claude.com/docs/en/plugins/manifest-reference)
- Claude Code provides a plugin data directory that persists across plugin updates. [Primary source](https://code.claude.com/docs/en/plugins/manifest-reference)
