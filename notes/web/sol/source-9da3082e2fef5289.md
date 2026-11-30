---
type: document
title: "RFC 2774 - An HTTP Extension Framework"
resource: https://datatracker.ietf.org/doc/rfc2774/
description: Findings from the retrieved public document.
source_sha256: e810dac640dc4fab625e66e26f7faab6d66507fd7dff8bcf9dc4f316794b824f
reading_scope: Full extracted publisher body
reviewed_chunks: 3
---

## Extracted text segment 1

- RFC 2774 proposes a generic mechanism that uses HTTP header fields to convey extension identifiers and related information. [Primary source](https://datatracker.ietf.org/doc/rfc2774/)
- RFC 2774 defines two scopes for extension declarations: hop-by-hop and end-to-end. [Primary source](https://datatracker.ietf.org/doc/rfc2774/)

## Extracted text segment 2

- RFC 2774 limits hop-by-hop HTTP extension declarations to a single connection. [Primary source](https://datatracker.ietf.org/doc/rfc2774/)
- RFC 2774 defines the Ext response header to acknowledge that the recipient fulfilled every mandatory end-to-end extension declared in the request. [Primary source](https://datatracker.ietf.org/doc/rfc2774/)

## Extracted text segment 3

- RFC 2774 summarizes how origin servers and proxies handle HTTP extensions by scope and strength, distinguishing hop-by-hop from end-to-end scope and optional from required strength. [Primary source](https://datatracker.ietf.org/doc/rfc2774/)
- In RFC 2774's HTTP/1.0 proxy example, the proxy forwards the request using HTTP/1.0 and preserves the original request method. [Primary source](https://datatracker.ietf.org/doc/rfc2774/)
