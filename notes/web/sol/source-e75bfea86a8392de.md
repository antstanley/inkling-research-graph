---
type: document
title: "Supported API for exclusive browser leases and final-dispatch authorization - Troubleshooting - OpenClaw Community"
resource: https://community.openclaw.ai/t/supported-api-for-exclusive-browser-leases-and-final-dispatch-authorization/586
description: Findings from the retrieved public document.
source_sha256: 579ff7a6cff3549ce47f9fed49feb2dffeda817899faafee1c26a77fbf29bc96
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- The authors are building a persistent queue to give one agent at a time exclusive use of each shared browser profile. [Primary source](https://community.openclaw.ai/t/supported-api-for-exclusive-browser-leases-and-final-dispatch-authorization/586)
- The authors report finding before_tool_call hooks during static inspection. They note that asynchronous steps can intervene before the browser action and are seeking a supported way to revalidate leases at dispatch. [Primary source](https://community.openclaw.ai/t/supported-api-for-exclusive-browser-leases-and-final-dispatch-authorization/586)
