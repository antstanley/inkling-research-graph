---
type: document
title: "Plugin testing - OpenClaw"
resource: https://docs.openclaw.ai/plugins/sdk-testing
description: Findings from the retrieved public document.
source_sha256: c77c0c8d45227ffc7e03b74fcc691ae5e5cabcb4bfc49541aaab4400c0147847
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- OpenClaw’s focused SDK testing subpaths are repository-local entry points for tests of its bundled plugins. [Primary source](https://docs.openclaw.ai/plugins/sdk-testing)
- The createTestPluginApi helper creates a minimal mock of the plugin API for unit tests that exercise registration directly. [Primary source](https://docs.openclaw.ai/plugins/sdk-testing)

## Extracted text segment 2

- The zero-usage test fixture creates fresh usage and nested cost objects and omits optional telemetry fields. [Primary source](https://docs.openclaw.ai/plugins/sdk-testing)
- Bundled plugin contract tests verify which plugins register providers and speech providers, and check registration shape and runtime contract compliance. [Primary source](https://docs.openclaw.ai/plugins/sdk-testing)
