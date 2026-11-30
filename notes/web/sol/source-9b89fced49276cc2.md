---
type: document
title: "Plugin loading reference - Claude Code Docs"
resource: https://code.claude.com/docs/en/plugins/loading
description: Findings from the retrieved public document.
source_sha256: f27e216d302bbb2e3033799bb111f9e435d9eb1aa28e04172df2c25b698a8cb0
reading_scope: Full extracted publisher body
reviewed_chunks: 3
---

## Extracted text segment 1

- Claude Code loads plugins from local installation records and cached files at startup without network access. [Primary source](https://code.claude.com/docs/en/plugins/loading)
- Claude Code loads project-scope plugins only after the workspace passes the trust check used for project allow rules. [Primary source](https://code.claude.com/docs/en/plugins/loading)

## Extracted text segment 2

- Claude Code resolves each plugin’s enabled setting independently, using the highest-precedence settings source that specifies that plugin. [Primary source](https://code.claude.com/docs/en/plugins/loading)
- Claude Code installs a copied plugin’s Node.js dependencies in its cached directory so the plugin’s hooks and MCP servers can load them. [Primary source](https://code.claude.com/docs/en/plugins/loading)

## Extracted text segment 3

- Claude Code uses a computed version to determine whether a plugin update should replace the cached copy. [Primary source](https://code.claude.com/docs/en/plugins/loading)
- In interactive sessions, Claude Code waits a random delay of up to ten minutes after the first user message before refreshing marketplaces with auto-update enabled. [Primary source](https://code.claude.com/docs/en/plugins/loading)
