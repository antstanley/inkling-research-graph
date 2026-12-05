---
type: document
title: "RFC 9562: Universally Unique IDentifiers (UUIDs) | RFC Editor Expand sidebar"
resource: https://www.rfc-editor.org/info/rfc9562/
description: Findings from the retrieved public document.
source_sha256: 7ef217a04d8cf23c001f2885057ccb3c85fd55df85f2e02d904a6405e3923209
reading_scope: Full extracted publisher body
reviewed_chunks: 8
---

## Extracted text segment 1

- RFC 9562 defines a Uniform Resource Name namespace for UUIDs. [Primary source](https://www.rfc-editor.org/info/rfc9562/)
- The authors of RFC 9562 compared 16 identifier implementations, examining features such as bit layout, timestamp precision, and collision handling. [Primary source](https://www.rfc-editor.org/info/rfc9562/)

## Extracted text segment 2

- The UUID variant field determines how the remaining bits are interpreted. [Primary source](https://www.rfc-editor.org/info/rfc9562/)
- The UUID version number occupies the four highest-order bits of octet 6. [Primary source](https://www.rfc-editor.org/info/rfc9562/)

## Extracted text segment 3

- UUIDv6 stores its timestamp bytes in descending order of significance to improve database locality. [Primary source](https://www.rfc-editor.org/info/rfc9562/)
- UUIDv7 uses its leading 48 bits to store a Unix timestamp with millisecond precision. [Primary source](https://www.rfc-editor.org/info/rfc9562/)

## Extracted text segment 4

- The specification gives UUIDv7 a 48-bit timestamp field that remains valid until the year 10889 AD. [Primary source](https://www.rfc-editor.org/info/rfc9562/)
- A UUID generator can preserve creation order within a single timestamp by incrementing a monotonic counter for each UUID in the batch. [Primary source](https://www.rfc-editor.org/info/rfc9562/)

## Extracted text segment 5

- A system-wide UUID generator can allocate timestamp blocks that per-process generators draw from until exhausted, reducing access to shared state. [Primary source](https://www.rfc-editor.org/info/rfc9562/)
- The specification requires name-based UUIDs generated at different times to match when the canonical name and namespace are the same. [Primary source](https://www.rfc-editor.org/info/rfc9562/)

## Extracted text segment 6

- UUIDv6 and UUIDv7 are designed to sort by direct byte comparison without parsing their fields. [Primary source](https://www.rfc-editor.org/info/rfc9562/)
- The specification recommends storing UUIDs in their native 128-bit binary form in databases where feasible. [Primary source](https://www.rfc-editor.org/info/rfc9562/)

## Extracted text segment 7

- The UUIDv1 and UUIDv6 test vectors use an identical 60-bit timestamp. [Primary source](https://www.rfc-editor.org/info/rfc9562/)
- The UUIDv7 test vector stores a Unix timestamp at millisecond precision in its first 48 bits. [Primary source](https://www.rfc-editor.org/info/rfc9562/)

## Extracted text segment 8

- The specification requires name-based UUIDs that use modern hash algorithms to use UUIDv8. [Primary source](https://www.rfc-editor.org/info/rfc9562/)
- The illustrative UUIDv8 example substitutes SHA-256 for SHA-1 in the name-based computation. [Primary source](https://www.rfc-editor.org/info/rfc9562/)
