---
type: document
title: "RFC 6709 - Design Considerations for Protocol Extensions"
resource: https://datatracker.ietf.org/doc/html/rfc6709
description: Findings from the retrieved public document.
source_sha256: db6f610eb7f7fc543f1ac849642705161814c23136f000906ef2d0acdad78158
reading_scope: Full extracted publisher body
reviewed_chunks: 8
---

## Extracted text segment 1

- RFC 6709 discusses how to design Internet protocols for extensibility and is intended for designers of base protocols and their extensions. [Primary source](https://datatracker.ietf.org/doc/html/rfc6709)
- RFC 6709 explains that well-designed extension mechanisms help protocols evolve by allowing incremental changes while preserving interoperability. [Primary source](https://datatracker.ietf.org/doc/html/rfc6709)

## Extracted text segment 2

- RFC 6709 says existing implementations should generally be able to ignore routine protocol extensions without adverse effects. [Primary source](https://datatracker.ietf.org/doc/html/rfc6709)
- RFC 6709 recommends coordinating protocol parameter assignments to prevent conflicts. [Primary source](https://datatracker.ietf.org/doc/html/rfc6709)

## Extracted text segment 3

- RFC 6709 cites HIP and LISP as experiments that received distinct code points outside the experimental range to avoid collisions across loosely coordinated sites. [Primary source](https://datatracker.ietf.org/doc/html/rfc6709)
- RFC 6709 recommends including examples of correct extension behavior in base protocol specifications so implementers can develop effective tests. [Primary source](https://datatracker.ietf.org/doc/html/rfc6709)

## Extracted text segment 4

- RFC 6709 recommends isolating new uses of critical Internet protocols from existing uses to protect reliability and security. [Primary source](https://datatracker.ietf.org/doc/html/rfc6709)
- RFC 6709 describes how the Robust Header Compression framework uses channel negotiation to agree on supported compression profiles. [Primary source](https://datatracker.ietf.org/doc/html/rfc6709)

## Extracted text segment 5

- RFC 6709 recommends widely supported encoding formats to improve interoperability and make protocols easier to extend. [Primary source](https://datatracker.ietf.org/doc/html/rfc6709)
- RFC 6709 reports that the 2004 EAP update changed method type allocation from First Come, First Served to Expert Review with Specification Required. [Primary source](https://datatracker.ietf.org/doc/html/rfc6709)

## Extracted text segment 6

- RFC 6709 recommends identifying unsupported extensions in error responses so the initiator can retry with reduced functionality. [Primary source](https://datatracker.ietf.org/doc/html/rfc6709)
- RFC 6709 recommends reviewing a protocol extension as thoroughly as the original protocol to verify that it preserves existing security guarantees. [Primary source](https://datatracker.ietf.org/doc/html/rfc6709)

## Extracted text segment 7

- RFC 6709 describes how RADIUS authentication servers can use a data dictionary to add attributes without changing server code. [Primary source](https://datatracker.ietf.org/doc/html/rfc6709)
- RFC 6709 reports that some SSLv3 and TLS implementations failed to establish connections when they encountered unknown extensions. [Primary source](https://datatracker.ietf.org/doc/html/rfc6709)

## Extracted text segment 8

- L2TP identifies each message type using the value of the Message Type AVP, which has attribute type 0. [Primary source](https://datatracker.ietf.org/doc/html/rfc6709)
- RFC 6709 explains that an L2TP recipient is expected to reject a message containing an unrecognized mandatory AVP and terminate the associated tunnel or session. [Primary source](https://datatracker.ietf.org/doc/html/rfc6709)
