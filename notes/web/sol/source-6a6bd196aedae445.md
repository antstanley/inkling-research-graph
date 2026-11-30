---
type: document
title: "SSH backend - OpenClaw"
resource: https://docs.openclaw.ai/gateway/sandboxing/ssh-backend
description: Findings from the retrieved public document.
source_sha256: 6b658516868ce63b0b8289afbc7aee091e5a150a9053d64400dacf760c405743
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- OpenClaw seeds a newly created remote sandbox workspace from the local workspace once, then performs sandbox operations directly on the remote workspace over SSH. [Primary source](https://docs.openclaw.ai/gateway/sandboxing/ssh-backend)
- The SSH filesystem bridge reads reply attachments from the remote sandbox workspace and applies the configured media size and file type limits. [Primary source](https://docs.openclaw.ai/gateway/sandboxing/ssh-backend)
