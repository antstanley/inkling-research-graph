---
type: document
title: "RFC 4122: A Universally Unique IDentifier (UUID) URN Namespace | RFC Editor Expand sidebar"
resource: https://www.rfc-editor.org/info/rfc4122/
description: Findings from the retrieved public document.
source_sha256: a8c91cc6e8cd69dd3baa36550d3a475ae95b01647e305b806a399b32d513524b
reading_scope: Full extracted publisher body
reviewed_chunks: 4
---

## Extracted text segment 1

- RFC 4122 defines a Uniform Resource Name namespace for UUIDs. [Primary source](https://www.rfc-editor.org/info/rfc4122/)
- RFC 4122 specifies that the variant field determines how the other bits in a UUID are interpreted. [Primary source](https://www.rfc-editor.org/info/rfc4122/)

## Extracted text segment 2

- RFC 4122 defines the nil UUID as a UUID with all 128 bits set to zero. [Primary source](https://www.rfc-editor.org/info/rfc4122/)
- RFC 4122 requires version 3 and version 5 UUIDs to be repeatable for the same name within the same namespace. [Primary source](https://www.rfc-editor.org/info/rfc4122/)

## Extracted text segment 3

- RFC 4122 describes generating version 1 UUIDs when an IEEE 802 address is unavailable or its use is undesirable. [Primary source](https://www.rfc-editor.org/info/rfc4122/)
- The sample implementation converts the namespace identifier to network byte order so machines with different byte orders hash it consistently. [Primary source](https://www.rfc-editor.org/info/rfc4122/)

## Extracted text segment 4

- The sample UUID formatter converts the hash to local byte order before setting the variant and version bits. [Primary source](https://www.rfc-editor.org/info/rfc4122/)
- The sample implementation generates a random node identifier when it cannot open the saved identifier file. [Primary source](https://www.rfc-editor.org/info/rfc4122/)
