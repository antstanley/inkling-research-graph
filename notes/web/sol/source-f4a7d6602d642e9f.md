---
type: document
title: "Security Advisories — Botan"
resource: https://botan.randombit.net/security.html
description: Findings from the retrieved public document.
source_sha256: ff93586d6a1d47e84e4522e4bfc84186a8b31fc3c55f37169065c1287a54c594
reading_scope: Full extracted publisher body
reviewed_chunks: 3
---

## Extracted text segment 1

- Botan reports that its password hash tuning relied on the system clock, making it sensitive to clock adjustments and concurrent load. [Primary source](https://botan.randombit.net/security.html)
- Botan reports that it now limits elliptic curve parameter sizes during ASN.1 decoding to curb excessive computation during primality checks. [Primary source](https://botan.randombit.net/security.html)

## Extracted text segment 2

- The source reports that Botan’s secure allocator could clear only part of an allocation before freeing it because it confused element counts with byte counts. [Primary source](https://botan.randombit.net/security.html)
- The source reports that a cycle in a certificate chain could cause Botan’s path validation to loop indefinitely and eventually exhaust memory. [Primary source](https://botan.randombit.net/security.html)

## Extracted text segment 3

- Botan rewrote its PKCS #1 v1.5 padding decoder to eliminate input-dependent indexing and branching. [Primary source](https://botan.randombit.net/security.html)
- Botan's release notes report that a Miller-Rabin implementation bug reduced the primality test to one random base. [Primary source](https://botan.randombit.net/security.html)
