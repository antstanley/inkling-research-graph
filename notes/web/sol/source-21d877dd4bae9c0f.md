---
type: document
title: "RFC 8062 - Anonymity Support for Kerberos"
resource: https://datatracker.ietf.org/doc/rfc8062/
description: Findings from the retrieved public document.
source_sha256: 48cfaf79c7e2f14fa11ac610e2a442ec317da6397c894e6fedcaff0850be0ec7
reading_scope: Full extracted publisher body
reviewed_chunks: 3
---

## Extracted text segment 1

- RFC 8062 defines extensions that let a Kerberos client communicate securely with an application service while keeping its identity private. [Primary source](https://datatracker.ietf.org/doc/rfc8062/)
- RFC 8062 reports that the Kerberos protocol it specifies interoperates across multiple implementations. [Primary source](https://datatracker.ietf.org/doc/rfc8062/)

## Extracted text segment 2

- RFC 8062 identifies anonymous PKINIT as the sole mechanism in the specification for issuing an anonymous ticket whose client realm is the anonymous realm. [Primary source](https://datatracker.ietf.org/doc/rfc8062/)
- The ticket session key is derived by combining the KDC contribution key with the reply key. [Primary source](https://datatracker.ietf.org/doc/rfc8062/)

## Extracted text segment 3

- RFC 8062 binds the Kerberos ticket to the Diffie-Hellman exchange by letting the client verify that the session key combines the KDC contribution and reply keys. [Primary source](https://datatracker.ietf.org/doc/rfc8062/)
- RFC 8062 requires Kerberos clients to confirm that a ticket is anonymous before communicating with the server. [Primary source](https://datatracker.ietf.org/doc/rfc8062/)
