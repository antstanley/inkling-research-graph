---
type: document
title: "RFC 9562 - Universally Unique IDentifiers (UUIDs)"
resource: https://datatracker.ietf.org/doc/html/rfc9562
description: Findings from the retrieved public document.
source_sha256: 6c2b9d0cbd37d6c5c2937c58cd8738378d27e44898c60550f566809900765f6d
reading_scope: Full extracted publisher body
reviewed_chunks: 8
---

## Extracted text segment 1

- RFC 9562 defines a Uniform Resource Name namespace for UUIDs. [Primary source](https://datatracker.ietf.org/doc/html/rfc9562)
- The authors report reviewing 16 identifier implementations to inform the design of new UUID versions. [Primary source](https://datatracker.ietf.org/doc/html/rfc9562)

## Extracted text segment 2

- The UUID variant field determines how all other bits in the identifier are interpreted. [Primary source](https://datatracker.ietf.org/doc/html/rfc9562)
- UUIDv1 uses a clock sequence to reduce the chance of duplicate identifiers when the clock moves backward or the node ID changes. [Primary source](https://datatracker.ietf.org/doc/html/rfc9562)

## Extracted text segment 3

- UUIDv6 preserves UUIDv1 field compatibility and reorders the timestamp from most to least significant to improve database locality. [Primary source](https://datatracker.ietf.org/doc/html/rfc9562)
- UUIDv7 stores a Unix Epoch timestamp in milliseconds in its highest 48 bits. [Primary source](https://datatracker.ietf.org/doc/html/rfc9562)

## Extracted text segment 4

- The specification uses 60-bit timestamps in UUIDv1 and UUIDv6 and a 48-bit timestamp in UUIDv7. [Primary source](https://datatracker.ietf.org/doc/html/rfc9562)
- A UUID generator can use a counter that increments for each UUID created within the same timestamp to preserve batch ordering. [Primary source](https://datatracker.ietf.org/doc/html/rfc9562)

## Extracted text segment 5

- The specification requires name-based UUIDs generated at different times to match when the canonical name and namespace are the same. [Primary source](https://datatracker.ietf.org/doc/html/rfc9562)
- UUIDv6 and UUIDv7 are designed to support sorting by direct comparison of their raw bytes. [Primary source](https://datatracker.ietf.org/doc/html/rfc9562)

## Extracted text segment 6

- The specification recommends storing UUIDs in binary form in databases where feasible and states that the text representation takes 288 bits for a 128-bit UUID. [Primary source](https://datatracker.ietf.org/doc/html/rfc9562)
- The specification recommends treating UUIDs as opaque identifiers and parsing their fields only when an application needs that information. [Primary source](https://datatracker.ietf.org/doc/html/rfc9562)

## Extracted text segment 7

- The UUIDv1 and UUIDv6 test vectors use the same 60-bit timestamp. [Primary source](https://datatracker.ietf.org/doc/html/rfc9562)
- The UUIDv7 test vector places a Unix epoch timestamp with millisecond precision in its first 48 bits. [Primary source](https://datatracker.ietf.org/doc/html/rfc9562)

## Extracted text segment 8

- The IETF Datatracker lists RFC 9562 as a Proposed Standard dated May 2024. [Primary source](https://datatracker.ietf.org/doc/html/rfc9562)
- RFC 9562 supersedes RFC 4122 and originated in the uuidrev working group. [Primary source](https://datatracker.ietf.org/doc/html/rfc9562)
