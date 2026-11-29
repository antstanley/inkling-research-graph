---
type: document
title: "RFC 6902: JavaScript Object Notation (JSON) Patch | RFC Editor Expand sidebar"
resource: https://www.rfc-editor.org/info/rfc6902/
description: Findings from the retrieved public document.
source_sha256: 4453224c50590fce88513a4e3b13bd5120d187ce3168b8a73360e9da69e6b083
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- RFC 6902 defines JSON Patch as a format for describing partial changes to a JSON document and specifies that it can be used with HTTP PATCH. [Primary source](https://www.rfc-editor.org/info/rfc6902/)
- JSON Patch applies operations in array order, and each operation uses the document produced by the preceding operation. [Primary source](https://www.rfc-editor.org/info/rfc6902/)

## Extracted text segment 2

- JSON Patch compares object members by matching their string keys and applying type-specific equality rules to their values. [Primary source](https://www.rfc-editor.org/info/rfc6902/)
- RFC 6902 illustrates HTTP PATCH atomicity with an example where a failed test leaves the document unchanged after a preceding replace operation. [Primary source](https://www.rfc-editor.org/info/rfc6902/)
