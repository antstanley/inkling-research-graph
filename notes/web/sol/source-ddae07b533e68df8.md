---
type: document
title: "Secrets - OpenClaw"
resource: https://docs.openclaw.ai/tools/secrets
description: Findings from the retrieved public document.
source_sha256: 92be0939032272727c5cbd3f10247b77757b1b8ad71ea2e48cb9cff82d1ff146
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- OpenClaw lets agents request credentials through a trusted prompt. The Gateway stores the submitted value and returns only entry metadata and a reference to the agent. [Primary source](https://docs.openclaw.ai/tools/secrets)
- Clearing a stored credential's allowed-host list disables Gateway egress substitution while preserving access through supported configuration references. [Primary source](https://docs.openclaw.ai/tools/secrets)
