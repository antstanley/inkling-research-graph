---
type: document
title: "PHP :: Sec Bug #73832 :: Use of uninitialized memory in unserialize()"
resource: https://bugs.php.net/bug.php?id=73832
description: Findings from the retrieved public document.
source_sha256: c5f926fad87c6562827f177c8be0d785bb13cdfd6c77196c2361f5850002f62c
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- PHP bug report 73832 describes the use of uninitialized memory during PHP deserialization. [Primary source](https://bugs.php.net/bug.php?id=73832)
- The reporter confirmed that the fuzzing samples that previously crashed PHP stopped causing segmentation faults after the patch. [Primary source](https://bugs.php.net/bug.php?id=73832)
