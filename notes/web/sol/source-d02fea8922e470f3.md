---
type: document
title: "draft-ietf-uuidrev-rfc4122bis-14"
resource: https://datatracker.ietf.org/doc/html/draft-ietf-uuidrev-rfc4122bis
description: Findings from the retrieved public document.
source_sha256: b9f9ea07cc0d2a336be1369ce7a7151644b93052c56e370db0019289c7068da5
reading_scope: Full extracted publisher body
reviewed_chunks: 9
---

## Extracted text segment 1

- The Internet-Draft defines UUIDs and their Uniform Resource Name namespace. [Primary source](https://datatracker.ietf.org/doc/html/draft-ietf-uuidrev-rfc4122bis)
- The draft reports that its authors compared 16 identifier implementations, examining traits such as bit layout, timestamp accuracy, and collision handling. [Primary source](https://datatracker.ietf.org/doc/html/draft-ietf-uuidrev-rfc4122bis)

## Extracted text segment 2

- The specification defines a UUID as 128 bits, or 16 octets. [Primary source](https://datatracker.ietf.org/doc/html/draft-ietf-uuidrev-rfc4122bis)
- The UUID variant field determines how the remaining bits are interpreted. [Primary source](https://datatracker.ietf.org/doc/html/draft-ietf-uuidrev-rfc4122bis)

## Extracted text segment 3

- UUIDv4 uses truly random or pseudorandom numbers to generate identifiers. [Primary source](https://datatracker.ietf.org/doc/html/draft-ietf-uuidrev-rfc4122bis)
- UUIDv6 stores the bytes of its 60-bit timestamp in descending order of significance. [Primary source](https://datatracker.ietf.org/doc/html/draft-ietf-uuidrev-rfc4122bis)

## Extracted text segment 4

- UUIDv7 stores a Unix timestamp in milliseconds in its most significant 48 bits, making the identifier sortable by timestamp. [Primary source](https://datatracker.ietf.org/doc/html/draft-ietf-uuidrev-rfc4122bis)
- UUIDv8 reserves 122 bits for implementation-defined data, supporting experimental and vendor-specific uses. [Primary source](https://datatracker.ietf.org/doc/html/draft-ietf-uuidrev-rfc4122bis)

## Extracted text segment 5

- UUIDv7 can use up to 12 bits for sub-millisecond timestamp precision, leaving room for random bits. [Primary source](https://datatracker.ietf.org/doc/html/draft-ietf-uuidrev-rfc4122bis)
- The specification recommends checking that each newly generated UUID is greater than the previous one. [Primary source](https://datatracker.ietf.org/doc/html/draft-ietf-uuidrev-rfc4122bis)

## Extracted text segment 6

- The specification requires name-based UUIDs generated at different times to match when the canonical name and namespace are the same. [Primary source](https://datatracker.ietf.org/doc/html/draft-ietf-uuidrev-rfc4122bis)
- UUIDv6 and UUIDv7 are designed to sort by raw byte order, allowing database indexes to order them without parsing their fields. [Primary source](https://datatracker.ietf.org/doc/html/draft-ietf-uuidrev-rfc4122bis)

## Extracted text segment 7

- The specification establishes a registry for commonly used UUID namespace identifiers. [Primary source](https://datatracker.ietf.org/doc/html/draft-ietf-uuidrev-rfc4122bis)
- The specification advises using time-based UUIDs as surrogate database keys. [Primary source](https://datatracker.ietf.org/doc/html/draft-ietf-uuidrev-rfc4122bis)

## Extracted text segment 8

- The appendix uses the same 60-bit timestamp for its UUIDv1 and UUIDv6 test vectors. [Primary source](https://datatracker.ietf.org/doc/html/draft-ietf-uuidrev-rfc4122bis)
- The UUIDv7 test vector puts a millisecond-precision Unix timestamp in the first 48 bits. [Primary source](https://datatracker.ietf.org/doc/html/draft-ietf-uuidrev-rfc4122bis)

## Extracted text segment 9

- The UUID Internet-Draft revision shown was a precursor to RFC 9562. [Primary source](https://datatracker.ietf.org/doc/html/draft-ietf-uuidrev-rfc4122bis)
- The Datatracker lists Proposed Standard as the UUID draft's intended RFC status. [Primary source](https://datatracker.ietf.org/doc/html/draft-ietf-uuidrev-rfc4122bis)
