---
type: document
title: "The POSTGRES Data Model†"
resource: https://dsf.berkeley.edu/papers/ERL-M87-13.pdf
description: Findings from the retrieved public document.
source_sha256: fd52db407dcb817e0663be845dea666f41e4df6c113373fc3403808fe44acd62
reading_scope: Full extracted publisher body
reviewed_chunks: 4
---

## Extracted text segment 1

- The POSTGRES data model lets a relation inherit attributes from multiple parent relations. [Primary source](https://dsf.berkeley.edu/papers/ERL-M87-13.pdf)
- POSTGRES retains historical data so POSTQUEL can query earlier states of the database. [Primary source](https://dsf.berkeley.edu/papers/ERL-M87-13.pdf)

## Extracted text segment 2

- POSTGRES supports queries over relation data that existed during a specified time period. [Primary source](https://dsf.berkeley.edu/papers/ERL-M87-13.pdf)
- POSTGRES lets users extend its type system by defining new atomic types as abstract data types. [Primary source](https://dsf.berkeley.edu/papers/ERL-M87-13.pdf)

## Extracted text segment 3

- POSTGRES can precompute the result of a procedure-type attribute and store it in the tuple, allowing an application to fetch the prepared form with a single tuple retrieval. [Primary source](https://dsf.berkeley.edu/papers/ERL-M87-13.pdf)
- POSTGRES stores procedure information in its system catalogs and loads the object code when a query calls the procedure. [Primary source](https://dsf.berkeley.edu/papers/ERL-M87-13.pdf)

## Extracted text segment 4

- The POSTGRES data model extends the relational model with abstract data types, procedure-valued data, and inheritance. [Primary source](https://dsf.berkeley.edu/papers/ERL-M87-13.pdf)
- The paper describes precomputing the procedure lookup query as a way to speed up procedure selection. [Primary source](https://dsf.berkeley.edu/papers/ERL-M87-13.pdf)
