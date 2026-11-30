---
type: document
title: "libpcre: invalid memory read in match (pcre_exec.c) | agostino's blog"
resource: https://blogs.gentoo.org/ago/2017/03/14/libpcre-invalid-memory-read-in-match-pcre_exec-c/
description: Findings from the retrieved public document.
source_sha256: fa0ceb2b77a29c32e1ca33f8ec1ed973e5bdde402fa5c5d787fb23331d55d3ac
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- The report says fuzz testing PCRE1 with pcretest uncovered an invalid memory read. [Primary source](https://blogs.gentoo.org/ago/2017/03/14/libpcre-invalid-memory-read-in-match-pcre_exec-c/)
- Upstream confirmed that the bug affected both PCRE1 and PCRE2 and reported fixing it in both libraries. [Primary source](https://blogs.gentoo.org/ago/2017/03/14/libpcre-invalid-memory-read-in-match-pcre_exec-c/)
