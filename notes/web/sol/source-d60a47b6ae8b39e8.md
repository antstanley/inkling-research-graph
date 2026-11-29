---
type: document
title: "Delayed allocation and the zero-length file problem - Theodore Ts'o"
resource: https://thunk.org/tytso/blog/2009/03/12/delayed-allocation-and-the-zero-length-file-problem/
description: Findings from the retrieved public document.
source_sha256: b5678d57b018f1008c9ce9d66868ef50a445dc98d94c2d4ba9fd62b1d02f0101
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- The source explains that ext4 uses delayed allocation to improve write efficiency and reduce file fragmentation. [Primary source](https://thunk.org/tytso/blog/2009/03/12/delayed-allocation-and-the-zero-length-file-problem/)
- The source describes three ext4 patches queued for Linux 2.6.30 that allocate pending blocks when an existing file is replaced. [Primary source](https://thunk.org/tytso/blog/2009/03/12/delayed-allocation-and-the-zero-length-file-problem/)
