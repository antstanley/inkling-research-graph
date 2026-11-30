---
type: document
title: "202540 – libteken assert() fail on teken.c line 231"
resource: https://bugs.freebsd.org/bugzilla/show_bug.cgi?id=202540
description: Findings from the retrieved public document.
source_sha256: 7a76ba55590b9a234a8b10442daa427a9bc00fbd241bd3194796bbe580dac3f3
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- The FreeBSD bug reporter says afl-fuzz uncovered the libteken assertion failure. [Primary source](https://bugs.freebsd.org/bugzilla/show_bug.cgi?id=202540)
- The FreeBSD fix stores the intermediate cursor row calculation in a 32-bit integer to prevent truncation. [Primary source](https://bugs.freebsd.org/bugzilla/show_bug.cgi?id=202540)
