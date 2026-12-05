---
type: document
title: "PostgreSQL: pgsql: Support automatically-updatable views."
resource: https://www.postgresql.org/message-id/E1ThToI-0000LZ-Df@gemulon.postgresql.org
description: Findings from the retrieved public document.
source_sha256: cd2c598072b6babe8254820d863047ad6f103761d44c2aa45d6d3e9dfd57e0d2
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- The PostgreSQL patch makes simple views automatically updatable based on SQL-92 rules. [Primary source](https://www.postgresql.org/message-id/E1ThToI-0000LZ-Df@gemulon.postgresql.org)
- PostgreSQL rewrites inserts, updates, and deletes on automatically updatable views into equivalent commands on the underlying table. [Primary source](https://www.postgresql.org/message-id/E1ThToI-0000LZ-Df@gemulon.postgresql.org)
