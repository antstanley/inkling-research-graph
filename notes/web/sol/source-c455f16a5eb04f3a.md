---
type: document
title: "PHP :: Sec Bug #68545 :: NULL pointer dereference in unserialize.c:var_push_dtor"
resource: https://bugs.php.net/bug.php?id=68545
description: Findings from the retrieved public document.
source_sha256: cea6500ad6e59553a9438a16ef353962f4f9c92390f94681d97181a15658c03d
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- PHP bug 68545 documents a null pointer dereference in var_push_dtor that caused a segmentation fault during deserialization. [Primary source](https://bugs.php.net/bug.php?id=68545)
- The reporter confirmed that the original test case ran without crashing after applying the patch to the PHP 5.5 branch. [Primary source](https://bugs.php.net/bug.php?id=68545)
