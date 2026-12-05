---
type: document
title: "RFC 4122 - A Universally Unique IDentifier (UUID) URN Namespace"
resource: https://datatracker.ietf.org/doc/html/rfc4122.html
description: Findings from the retrieved public document.
source_sha256: 41c00a629fa10e2d4f9a7277f327d522af20a2399e19bb3f84ecf761471d5ab9
reading_scope: Full extracted publisher body
reviewed_chunks: 4
---

## Extracted text segment 1

- RFC 4122 defines a Uniform Resource Name namespace for UUIDs. [Primary source](https://datatracker.ietf.org/doc/html/rfc4122.html)
- RFC 4122 specifies that each UUID field is encoded with its most significant byte first by default. [Primary source](https://datatracker.ietf.org/doc/html/rfc4122.html)

## Extracted text segment 2

- Version 1 UUIDs use a clock sequence to reduce the risk of duplicates when the system clock moves backward or the node ID changes. [Primary source](https://datatracker.ietf.org/doc/html/rfc4122.html)
- Version 3 and version 5 UUIDs are deterministic within a namespace. Reusing the same name in the same namespace yields the same UUID. [Primary source](https://datatracker.ietf.org/doc/html/rfc4122.html)

## Extracted text segment 3

- RFC 4122 describes how to generate a version 1 UUID with a random node identifier when an IEEE 802 address is unavailable or its use is undesired. [Primary source](https://datatracker.ietf.org/doc/html/rfc4122.html)
- RFC 4122 reports testing its sample UUID implementation on Red Hat Linux 4.0 with GCC 2.7.2 and Windows NT 4.0 with Visual C++ 5.0. [Primary source](https://datatracker.ietf.org/doc/html/rfc4122.html)

## Extracted text segment 4

- The sample SHA-1 implementation converts the namespace ID to network byte order so that name-based UUIDs are consistent across machines with different byte orders. [Primary source](https://datatracker.ietf.org/doc/html/rfc4122.html)
- Appendix C presents selected namespace UUIDs both as initialized C structures and as strings. [Primary source](https://datatracker.ietf.org/doc/html/rfc4122.html)
