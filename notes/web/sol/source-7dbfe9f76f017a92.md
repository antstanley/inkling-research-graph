---
type: document
title: "RFC 4122 - A Universally Unique IDentifier (UUID) URN Namespace"
resource: https://datatracker.ietf.org/doc/rfc4122/
description: Findings from the retrieved public document.
source_sha256: c76ceb1362d0f8916d6274821090d7090b67199a2fb837e23cf7b53b046c882d
reading_scope: Full extracted publisher body
reviewed_chunks: 4
---

## Extracted text segment 1

- RFC 4122 defines a Uniform Resource Name namespace for UUIDs. [Primary source](https://datatracker.ietf.org/doc/rfc4122/)
- RFC 4122 specifies that each UUID field is encoded in network byte order by default. [Primary source](https://datatracker.ietf.org/doc/rfc4122/)

## Extracted text segment 2

- RFC 4122 defines the nil UUID as a UUID whose 128 bits are all zero. [Primary source](https://datatracker.ietf.org/doc/rfc4122/)
- RFC 4122 requires repeated generation of a name-based UUID from the same name and namespace to produce the same value. [Primary source](https://datatracker.ietf.org/doc/rfc4122/)

## Extracted text segment 3

- RFC 4122 explains that predictable randomness makes UUIDs easier to guess and advises using a separate mechanism for access control. [Primary source](https://datatracker.ietf.org/doc/rfc4122/)
- RFC 4122 reports that its sample UUID implementation was tested on Red Hat Linux 4.0 and Windows NT 4.0. [Primary source](https://datatracker.ietf.org/doc/rfc4122/)

## Extracted text segment 4

- The sample creates version 3 UUIDs by hashing the namespace identifier and name with MD5. [Primary source](https://datatracker.ietf.org/doc/rfc4122/)
- The sample expresses UUID time in 100-nanosecond ticks measured from October 15, 1582. [Primary source](https://datatracker.ietf.org/doc/rfc4122/)
