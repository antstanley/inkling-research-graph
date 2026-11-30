---
type: document
title: "202326 – libteken assert() fail and result in kernel panic"
resource: https://bugs.freebsd.org/bugzilla/show_bug.cgi?id=202326
description: Findings from the retrieved public document.
source_sha256: 339af1b065b0dbaa8ded90dfd191090bfd895c339a180e0ad5820d99153cfb71
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- The FreeBSD bug report says a libteken assertion failure could panic the kernel because the syscons kernel driver uses the library. [Primary source](https://bugs.freebsd.org/bugzilla/show_bug.cgi?id=202326)
- The bug reporter confirmed that FreeBSD revision 286798 fixed every local crash test case they had reported. [Primary source](https://bugs.freebsd.org/bugzilla/show_bug.cgi?id=202326)
