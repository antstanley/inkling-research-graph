---
type: document
title: "PHP :: Sec Bug #70385 :: Buffer over-read in exif_read_data with TIFF IFD tag byte value of 32 bytes"
resource: https://bugs.php.net/bug.php?id=70385
description: Findings from the retrieved public document.
source_sha256: 123148c24759bf339d54103bab5230d8b6ba90c7638972dc151e8742e6fcffaa
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- PHP bug report 70385 documents a buffer over-read in exif_read_data while processing TIFF metadata. [Primary source](https://bugs.php.net/bug.php?id=70385)
- The report credits the American Fuzzy Lop fuzzer with finding the TIFF file that exposed the bug. [Primary source](https://bugs.php.net/bug.php?id=70385)
