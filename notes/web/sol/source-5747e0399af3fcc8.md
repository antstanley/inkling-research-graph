---
type: document
title: "Completion - OpenClaw"
resource: https://docs.openclaw.ai/cli/completion
description: Findings from the retrieved public document.
source_sha256: 0c14f6042c4e41120fa816e0a88d0553906167283030cfaa8794cf6e19516cc1
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- OpenClaw can generate shell completion scripts, cache them in its state directory, and optionally configure the shell profile to load the cached script. [Primary source](https://docs.openclaw.ai/cli/completion)
- OpenClaw loads the full command tree, including plugin commands, when generating completions so that nested subcommands are included. [Primary source](https://docs.openclaw.ai/cli/completion)
