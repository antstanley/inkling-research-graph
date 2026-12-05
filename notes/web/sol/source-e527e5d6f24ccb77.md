---
type: document
title: "Credentials in managed agents {% id=\"credentials\" %}"
resource: https://aistudio.google.com/docs/agent-credentials.md
description: Findings from the retrieved public document.
source_sha256: c3cab5b800940c6158c5a8794efd9da7e08f7f7c0ff21af3969d9a3d816360a7
reading_scope: Full extracted publisher body
reviewed_chunks: 4
---

## Extracted text segment 1

- Managed agents authenticate to third-party services through an egress proxy that injects server-stored secrets at request time. [Primary source](https://aistudio.google.com/docs/agent-credentials.md)
- The proxy automatically refreshes OAuth 2.0 access tokens as they expire. [Primary source](https://aistudio.google.com/docs/agent-credentials.md)

## Extracted text segment 2

- Explicit request headers take precedence when they set the same key as a stored credential. [Primary source](https://aistudio.google.com/docs/agent-credentials.md)
- The proxy resolves environment variable credential placeholders only for outbound requests to domains trusted by that credential. [Primary source](https://aistudio.google.com/docs/agent-credentials.md)

## Extracted text segment 3

- The proxy refreshes stored access tokens when they expire. [Primary source](https://aistudio.google.com/docs/agent-credentials.md)
- The proxy rejects outbound requests that place a secret placeholder outside the configured substitution locations. [Primary source](https://aistudio.google.com/docs/agent-credentials.md)

## Extracted text segment 4

- The credential API returns HTTP 409 when a credential with the same ID already exists. [Primary source](https://aistudio.google.com/docs/agent-credentials.md)
- The credential API rejects unrecognized fields and identifies the offending field in the error. [Primary source](https://aistudio.google.com/docs/agent-credentials.md)
