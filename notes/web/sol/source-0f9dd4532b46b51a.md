---
type: document
title: "RFC 2652 - MIME Object Definitions for the Common Indexing Protocol (CIP)"
resource: https://datatracker.ietf.org/doc/rfc2652/
description: Findings from the retrieved public document.
source_sha256: 76712fe2b44c88017e7786bdee55a3a338f724ee93749f5b6a2aa95b998143c0
reading_scope: Full extracted publisher body
reviewed_chunks: 3
---

## Extracted text segment 1

- The Common Indexing Protocol lets servers exchange indexing information to help route queries. [Primary source](https://datatracker.ietf.org/doc/rfc2652/)
- CIP wraps indexes in MIME objects to standardize how parameters are specified across index types. [Primary source](https://datatracker.ietf.org/doc/rfc2652/)

## Extracted text segment 2

- RFC 2652 requires CIP poll replies that return index objects to use a MIME multipart/mixed message, even when only one object is returned. [Primary source](https://datatracker.ietf.org/doc/rfc2652/)
- RFC 2652 warns that exported CIP indexes can disclose proprietary information unless the indexed content is carefully controlled. [Primary source](https://datatracker.ietf.org/doc/rfc2652/)

## Extracted text segment 3

- RFC 2652 defines application/index.response to encode replies to CIP commands exchanged by hosts that share indices to route referrals. [Primary source](https://datatracker.ietf.org/doc/rfc2652/)
- RFC 2652 limits types in the index object tree to representations of database summaries used to generate referrals. [Primary source](https://datatracker.ietf.org/doc/rfc2652/)
