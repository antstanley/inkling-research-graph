---
type: document
title: "libpcre: two stack-based buffer overflow write in pcre32_copy_substring (pcre_get.c) | agostino's blog"
resource: https://blogs.gentoo.org/ago/2017/03/20/libpcre-two-stack-based-buffer-overflow-write-in-pcre32_copy_substring-pcre_get-c/
description: Findings from the retrieved public document.
source_sha256: 7852c408c90cae9e6884a3782897b04dfb12de9870ed71d63211d48a371610ac
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- The report says fuzzing libpcre1 with pcretest revealed two out-of-bounds writes to a stack buffer in pcre32_copy_substring. [Primary source](https://blogs.gentoo.org/ago/2017/03/20/libpcre-two-stack-based-buffer-overflow-write-in-pcre32_copy_substring-pcre_get-c/)
- The report identifies libpcre 8.40 as affected and lists 8.41 as the fixed version. [Primary source](https://blogs.gentoo.org/ago/2017/03/20/libpcre-two-stack-based-buffer-overflow-write-in-pcre32_copy_substring-pcre_get-c/)
