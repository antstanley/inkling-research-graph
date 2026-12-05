---
type: document
title: "draft-ietf-uuidrev-rfc4122bis-14"
resource: http://web.archive.org/web/20260407003007/https://datatracker.ietf.org/doc/html/draft-ietf-uuidrev-rfc4122bis
description: Findings from the retrieved public document.
source_sha256: b54350a7153087f6cb6a4d41dbb01da2eb5d7675d9faff49118e580a5b82b213
reading_scope: Full extracted publisher body
reviewed_chunks: 9
---

## Extracted text segment 1

- The draft specifies 128-bit UUIDs that can be generated without central registration. [Primary source](http://web.archive.org/web/20260407003007/https://datatracker.ietf.org/doc/html/draft-ietf-uuidrev-rfc4122bis)
- The draft reports reviewing 16 identifier implementations for design patterns in bit layout, timestamps, and collision handling. [Primary source](http://web.archive.org/web/20260407003007/https://datatracker.ietf.org/doc/html/draft-ietf-uuidrev-rfc4122bis)

## Extracted text segment 2

- The specification defines a UUID as 16 octets, or 128 bits. [Primary source](http://web.archive.org/web/20260407003007/https://datatracker.ietf.org/doc/html/draft-ietf-uuidrev-rfc4122bis)
- The UUID variant field determines how the remaining bits are interpreted. [Primary source](http://web.archive.org/web/20260407003007/https://datatracker.ietf.org/doc/html/draft-ietf-uuidrev-rfc4122bis)

## Extracted text segment 3

- UUIDv1 uses a clock sequence to reduce the risk of duplicate identifiers when the system clock moves backward or the node ID changes. [Primary source](http://web.archive.org/web/20260407003007/https://datatracker.ietf.org/doc/html/draft-ietf-uuidrev-rfc4122bis)
- UUIDv6 orders its timestamp bytes from most to least significant to improve database locality. [Primary source](http://web.archive.org/web/20260407003007/https://datatracker.ietf.org/doc/html/draft-ietf-uuidrev-rfc4122bis)

## Extracted text segment 4

- UUIDv7 stores a Unix timestamp in milliseconds in its most significant 48 bits. [Primary source](http://web.archive.org/web/20260407003007/https://datatracker.ietf.org/doc/html/draft-ietf-uuidrev-rfc4122bis)
- The Nil UUID uses an all-zero 128-bit value to represent the absence of a UUID. [Primary source](http://web.archive.org/web/20260407003007/https://datatracker.ietf.org/doc/html/draft-ietf-uuidrev-rfc4122bis)

## Extracted text segment 5

- UUIDv7 can use extra system clock precision to replace up to 12 random bits immediately after the timestamp. [Primary source](http://web.archive.org/web/20260407003007/https://datatracker.ietf.org/doc/html/draft-ietf-uuidrev-rfc4122bis)
- Fixed-length dedicated counters are randomly initialized at the start of each new timestamp tick. [Primary source](http://web.archive.org/web/20260407003007/https://datatracker.ietf.org/doc/html/draft-ietf-uuidrev-rfc4122bis)

## Extracted text segment 6

- The specification requires the same canonical name in the same namespace to produce the same UUID across repeated generations. [Primary source](http://web.archive.org/web/20260407003007/https://datatracker.ietf.org/doc/html/draft-ietf-uuidrev-rfc4122bis)
- The specification recommends storing UUIDs in their 128-bit binary form in databases where feasible. [Primary source](http://web.archive.org/web/20260407003007/https://datatracker.ietf.org/doc/html/draft-ietf-uuidrev-rfc4122bis)

## Extracted text segment 7

- The specification defines a registry for widely used UUID namespace identifiers. [Primary source](http://web.archive.org/web/20260407003007/https://datatracker.ietf.org/doc/html/draft-ietf-uuidrev-rfc4122bis)
- The specification requires applications to use access controls that do not rely on possession of a UUID alone. [Primary source](http://web.archive.org/web/20260407003007/https://datatracker.ietf.org/doc/html/draft-ietf-uuidrev-rfc4122bis)

## Extracted text segment 8

- The source uses an identical 60-bit timestamp for its UUIDv1 and UUIDv6 test vectors. [Primary source](http://web.archive.org/web/20260407003007/https://datatracker.ietf.org/doc/html/draft-ietf-uuidrev-rfc4122bis)
- In the source’s UUIDv7 test vector, a Unix epoch timestamp in milliseconds occupies the first 48 bits. [Primary source](http://web.archive.org/web/20260407003007/https://datatracker.ietf.org/doc/html/draft-ietf-uuidrev-rfc4122bis)

## Extracted text segment 9

- The UUID revision Internet-Draft was ultimately published as RFC 9562. [Primary source](http://web.archive.org/web/20260407003007/https://datatracker.ietf.org/doc/html/draft-ietf-uuidrev-rfc4122bis)
- The UUID revision draft lists Proposed Standard as its intended RFC status. [Primary source](http://web.archive.org/web/20260407003007/https://datatracker.ietf.org/doc/html/draft-ietf-uuidrev-rfc4122bis)
