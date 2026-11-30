---
type: document
title: "RFC 2168 - Resolution of Uniform Resource Identifiers using the Domain Name System"
resource: https://datatracker.ietf.org/doc/rfc2168/
description: Findings from the retrieved public document.
source_sha256: 7e5a1d47a17adcbf51c7bab0a74d6747ac38be945c9d794a357cb3401e2778b0
reading_scope: Full extracted publisher body
reviewed_chunks: 4
---

## Extracted text segment 1

- RFC 2168 proposes an experimental DNS-based service that uses NAPTR records to map parts of URIs to domain names for resolver discovery. [Primary source](https://datatracker.ietf.org/doc/rfc2168/)
- RFC 2168 describes how NAPTR and SRV records can support resolver replication across multiple hosts for fault tolerance and load balancing. [Primary source](https://datatracker.ietf.org/doc/rfc2168/)

## Extracted text segment 2

- RFC 2168 specifies that the NAPTR S flag directs the next DNS lookup to SRV records. [Primary source](https://datatracker.ietf.org/doc/rfc2168/)
- RFC 2168 estimates that bundling SRV and address records with terminal NAPTR responses, together with a long namespace TTL, would bring DUNS URN resolution close to one DNS query on average. [Primary source](https://datatracker.ietf.org/doc/rfc2168/)

## Extracted text segment 3

- RFC 2168 describes a substitution expression that transforms the original URI into the domain name for the next DNS lookup. [Primary source](https://datatracker.ietf.org/doc/rfc2168/)
- RFC 2168 recommends that clients verify the rewritten hostname is valid before querying it. [Primary source](https://datatracker.ietf.org/doc/rfc2168/)

## Extracted text segment 4

- RFC 2168 describes how to locate a resolver using DNS. [Primary source](https://datatracker.ietf.org/doc/rfc2168/)
- RFC 2168 assigns responsibility for resolver communication security to the specifications for individual resolver communication protocols. [Primary source](https://datatracker.ietf.org/doc/rfc2168/)
