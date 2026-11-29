---
type: document
title: "Storing UUID Values in MySQL"
resource: https://web.archive.org/web/20201129230946/https://www.percona.com/blog/2014/12/19/store-uuid-optimized-way/
description: Findings from the retrieved public document.
source_sha256: 95b4e6c63767bbb1e4776a79350d88bf976dc181cb14a37527b575e2b0a34d14
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- The article rearranges the timestamp fields of version 1 UUIDs so that values generated over time sort more nearly in sequence. [Primary source](https://web.archive.org/web/20201129230946/https://www.percona.com/blog/2014/12/19/store-uuid-optimized-way/)
- In a 25-million-row benchmark, the author reports that the table with standard UUID primary keys was almost 50% larger than the table with reordered UUID primary keys. [Primary source](https://web.archive.org/web/20201129230946/https://www.percona.com/blog/2014/12/19/store-uuid-optimized-way/)

## Extracted text segment 2

- Rick James explains that reordering version 1 UUIDs can improve lookup locality when the index exceeds cache capacity and queries cluster in time. [Primary source](https://web.archive.org/web/20201129230946/https://www.percona.com/blog/2014/12/19/store-uuid-optimized-way/)
- MySQL 8 can reorder UUID groups during binary conversion using the swap flag in UUID_TO_BIN. [Primary source](https://web.archive.org/web/20201129230946/https://www.percona.com/blog/2014/12/19/store-uuid-optimized-way/)
