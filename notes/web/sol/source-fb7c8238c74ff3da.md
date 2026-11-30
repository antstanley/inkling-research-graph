---
type: document
title: "RFC 2651 - The Architecture of the Common Indexing Protocol (CIP)"
resource: https://datatracker.ietf.org/doc/rfc2651/
description: Findings from the retrieved public document.
source_sha256: a0586f097bc335d69173c2cacad69df0bfc6514e81398e67d67303ac84b33bf3
reading_scope: Full extracted publisher body
reviewed_chunks: 3
---

## Extracted text segment 1

- The Common Indexing Protocol lets servers exchange indexing information to direct queries toward servers likely to hold the requested data. [Primary source](https://datatracker.ietf.org/doc/rfc2651/)
- A CIP index object carries processing metadata in its header and the index itself in its payload. [Primary source](https://datatracker.ietf.org/doc/rfc2651/)

## Extracted text segment 2

- CIP uses protocol exchanges between servers to transfer index objects and the native data access protocol to answer queries and send referrals. [Primary source](https://datatracker.ietf.org/doc/rfc2651/)
- RFC 2651 explains that combining index objects can reduce index redundancy while lengthening referral chains. [Primary source](https://datatracker.ietf.org/doc/rfc2651/)

## Extracted text segment 3

- CIP query routing uses index information to direct queries toward the servers that hold matching data. [Primary source](https://datatracker.ietf.org/doc/rfc2651/)
- RFC 2651 notes that cycles in a CIP mesh can cause clients that follow referrals to loop indefinitely. [Primary source](https://datatracker.ietf.org/doc/rfc2651/)
