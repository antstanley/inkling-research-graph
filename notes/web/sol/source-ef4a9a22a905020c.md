---
type: document
title: "draft-peabody-dispatch-new-uuid-format-02"
resource: https://datatracker.ietf.org/doc/html/draft-peabody-dispatch-new-uuid-format-02
description: Findings from the retrieved public document.
source_sha256: 8ee6dcfd60a6c406e710bf35996d626769762053b440216d14983bfe05c01dd0
reading_scope: Full extracted publisher body
reviewed_chunks: 4
---

## Extracted text segment 1

- The Internet-Draft proposes three new time-based UUID versions for use as database keys. [Primary source](https://datatracker.ietf.org/doc/html/draft-peabody-dispatch-new-uuid-format-02)
- The draft reports comparing 16 identifier implementations across characteristics including timestamp precision, encoding, and collision handling. [Primary source](https://datatracker.ietf.org/doc/html/draft-peabody-dispatch-new-uuid-format-02)

## Extracted text segment 2

- The source describes a UUIDv6 algorithm that saves the current timestamp and clock sequence for the next UUID generation. [Primary source](https://datatracker.ietf.org/doc/html/draft-peabody-dispatch-new-uuid-format-02)
- The UUIDv7 layout described in the source uses a 36-bit Unix timestamp and supports variable sub-second precision. [Primary source](https://datatracker.ietf.org/doc/html/draft-peabody-dispatch-new-uuid-format-02)

## Extracted text segment 3

- The source describes UUIDv7 subsecond values as binary fractions with the most significant bits first. [Primary source](https://datatracker.ietf.org/doc/html/draft-peabody-dispatch-new-uuid-format-02)
- The source describes UUIDv8 as a customizable format with variable-length timestamp, clock sequence, and node fields. [Primary source](https://datatracker.ietf.org/doc/html/draft-peabody-dispatch-new-uuid-format-02)

## Extracted text segment 4

- The draft recommends storing UUIDs in databases as 128-bit binary values where possible. [Primary source](https://datatracker.ietf.org/doc/html/draft-peabody-dispatch-new-uuid-format-02)
- The draft allows distributed generators to reserve some of the node field’s random bits for a pseudorandom machine identifier. [Primary source](https://datatracker.ietf.org/doc/html/draft-peabody-dispatch-new-uuid-format-02)
