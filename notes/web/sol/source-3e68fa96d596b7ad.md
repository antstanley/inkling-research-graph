---
type: document
title: "Plugin dependency resolution - OpenClaw"
resource: https://docs.openclaw.ai/plugins/dependency-resolution
description: Findings from the retrieved public document.
source_sha256: 8b6b055a93d6e293a839d209e7b83d84ee7480288375aa2036f66458f3145dff
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- OpenClaw resolves plugin dependencies only when installing or updating a plugin. [Primary source](https://docs.openclaw.ai/plugins/dependency-resolution)
- OpenClaw scans each managed npm project before trusting the installation and removes the project on uninstall, including any dependencies hoisted into it. [Primary source](https://docs.openclaw.ai/plugins/dependency-resolution)

## Extracted text segment 2

- OpenClaw treats public package entrypoints as root-owned when checking dependency declarations. [Primary source](https://docs.openclaw.ai/plugins/dependency-resolution)
- The standalone plugin build fails if a declared source file is missing. [Primary source](https://docs.openclaw.ai/plugins/dependency-resolution)
