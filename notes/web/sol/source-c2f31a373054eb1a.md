---
type: document
title: "Secure file operations - OpenClaw"
resource: https://docs.openclaw.ai/gateway/security/secure-file-operations
description: Findings from the retrieved public document.
source_sha256: 67542cf519356a1a32441cb307d5ecf35d0979e0999684671a320e3987aa2c91
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- OpenClaw uses fs-safe to constrain local file operations when trusted gateway code receives untrusted path names. [Primary source](https://docs.openclaw.ai/gateway/security/secure-file-operations)
- With the native helper disabled, fs-safe still enforces byte limits on reads and archive extraction. [Primary source](https://docs.openclaw.ai/gateway/security/secure-file-operations)
