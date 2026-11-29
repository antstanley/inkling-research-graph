---
type: document
title: "THE DESIGN OF POSTGRES"
resource: https://dsf.berkeley.edu/papers/ERL-M85-95.pdf
description: Findings from the retrieved public document.
source_sha256: 68485bcaf94eabb5d093dd0db3806ebf8f464e9bb273e511bf547d9c1e6b192e
reading_scope: Full extracted publisher body
reviewed_chunks: 6
---

## Extracted text segment 1

- The paper presents POSTGRES as the successor to the INGRES relational database system. [Primary source](https://dsf.berkeley.edu/papers/ERL-M85-95.pdf)
- The authors propose managing the recovery log as ordinary database data to simplify crash recovery code and make historical data accessible. [Primary source](https://dsf.berkeley.edu/papers/ERL-M85-95.pdf)

## Extracted text segment 2

- POSTQUEL fields can represent complex objects by retrieving their constituent subobjects from other relations. [Primary source](https://dsf.berkeley.edu/papers/ERL-M85-95.pdf)
- POSTQUEL lets users query a historical snapshot by specifying a time when defining a tuple variable. [Primary source](https://dsf.berkeley.edu/papers/ERL-M85-95.pdf)

## Extracted text segment 3

- POSTGRES uses backward-chaining rules to infer virtual column values on demand. [Primary source](https://dsf.berkeley.edu/papers/ERL-M85-95.pdf)
- POSTGRES portals let applications access query results in arbitrary order and fetch multiple records in one operation. [Primary source](https://dsf.berkeley.edu/papers/ERL-M85-95.pdf)

## Extracted text segment 4

- The POSTGRES design proposes caching both the compiled access plan and the result of procedural queries. [Primary source](https://dsf.berkeley.edu/papers/ERL-M85-95.pdf)
- The proposed POSTGRES storage system keeps recent tuples and secondary indexes on magnetic disk and archives historical tuples on optical disk. [Primary source](https://dsf.berkeley.edu/papers/ERL-M85-95.pdf)

## Extracted text segment 5

- POSTGRES creates a new tuple on update and records the updating transaction’s identifier and timestamp in the old tuple. [Primary source](https://dsf.berkeley.edu/papers/ERL-M85-95.pdf)
- For transactions between T2 and T3, a zero in the accelerator bitmap confirms commitment. A set bit requires checking the transaction log. [Primary source](https://dsf.berkeley.edu/papers/ERL-M85-95.pdf)

## Extracted text segment 6

- The proposed POSTGRES vacuum process writes historical records to archival storage before removing them from magnetic disk. [Primary source](https://dsf.berkeley.edu/papers/ERL-M85-95.pdf)
- The proposed POSTGRES versioning scheme uses a separate differential file for each version to track tuples added to or removed from the base relation. [Primary source](https://dsf.berkeley.edu/papers/ERL-M85-95.pdf)
