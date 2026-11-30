---
type: document
title: "Troubleshoot plugins - Claude Code Docs"
resource: https://code.claude.com/docs/en/plugins/troubleshooting
description: Findings from the retrieved public document.
source_sha256: fbf04f2b2d33096e3b982ba2bb4325ee215e7a33940454258bf46aa3e1f1c967
reading_scope: Full extracted publisher body
reviewed_chunks: 7
---

## Extracted text segment 1

- The troubleshooting guide groups Claude Code plugin and marketplace errors by the stage that produces them and gives a cause and a fix for each entry. [Primary source](https://code.claude.com/docs/en/plugins/troubleshooting)
- Claude Code marketplaces are plugin catalogs that can be added from a Git repository, a URL, or a local path. [Primary source](https://code.claude.com/docs/en/plugins/troubleshooting)

## Extracted text segment 2

- The documentation states that Claude Code allows 120 seconds by default for initial marketplace clones and update re-clones. [Primary source](https://code.claude.com/docs/en/plugins/troubleshooting)
- Claude Code rejects a plugin archive when its SHA-256 digest differs from the digest pinned in the marketplace entry, leaving the plugin cache unchanged. [Primary source](https://code.claude.com/docs/en/plugins/troubleshooting)

## Extracted text segment 3

- Claude Code checks reserved marketplace names on each load or refresh and blocks marketplaces with unauthorized sources along with their installed plugins. [Primary source](https://code.claude.com/docs/en/plugins/troubleshooting)
- Claude Code distinguishes plugin manifests with invalid JSON from manifests that parse successfully but fail schema validation. [Primary source](https://code.claude.com/docs/en/plugins/troubleshooting)

## Extracted text segment 4

- An unmet dependency can cause a Claude Code plugin installation to fail or leave the installed plugin disabled. [Primary source](https://code.claude.com/docs/en/plugins/troubleshooting)
- Claude Code’s plugin list shows each installed plugin’s version, scope, and status. [Primary source](https://code.claude.com/docs/en/plugins/troubleshooting)

## Extracted text segment 5

- Claude Code copies installed plugins into its cache, so paths that depend on the original source directory can fail after installation. [Primary source](https://code.claude.com/docs/en/plugins/troubleshooting)
- Claude Code skips starting a bundled MCP server if a required setting is missing or a saved value fails the bundle’s validation. The rest of the plugin remains usable. [Primary source](https://code.claude.com/docs/en/plugins/troubleshooting)

## Extracted text segment 6

- Claude Code loads installed plugins from its cache, so relative paths to files outside the plugin directory can break after installation. [Primary source](https://code.claude.com/docs/en/plugins/troubleshooting)
- When a marketplace is added by a direct URL to its manifest, Claude Code downloads the manifest alone, so plugin sources specified as relative paths fail to install. [Primary source](https://code.claude.com/docs/en/plugins/troubleshooting)

## Extracted text segment 7

- Claude Code’s marketplace validator checks locally sourced plugin entries and warns when an entry’s version differs from the version in the plugin manifest. [Primary source](https://code.claude.com/docs/en/plugins/troubleshooting)
- Claude Code treats seed-managed marketplaces as read-only and skips them during bulk marketplace updates. [Primary source](https://code.claude.com/docs/en/plugins/troubleshooting)
