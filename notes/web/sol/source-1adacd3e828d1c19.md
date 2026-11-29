---
type: document
title: "MySQL :: MySQL 9.7 Reference Manual :: 14.25 Miscellaneous Functions"
resource: https://dev.mysql.com/doc/refman/9.7/en/miscellaneous-functions.html
description: Findings from the retrieved public document.
source_sha256: 23de3b579658fb8a433887a16ad35ba4ffab714a14fe6b1807d42d777ec2d8c8
reading_scope: Selected publisher passages
---

- In MySQL 9.7, ANY_VALUE() bypasses the ONLY_FULL_GROUP_BY check for its argument while preserving the argument’s value and type. [Primary source](https://dev.mysql.com/doc/refman/9.7/en/miscellaneous-functions.html)
- ETAG() computes a 128-bit hash per row from supplied values. Reordering the arguments leaves the hash unchanged. [Primary source](https://dev.mysql.com/doc/refman/9.7/en/miscellaneous-functions.html)
- With WITH ROLLUP, GROUPING() returns 1 for a NULL that marks a super-aggregate and 0 for a regular value, including a regular NULL. [Primary source](https://dev.mysql.com/doc/refman/9.7/en/miscellaneous-functions.html)
