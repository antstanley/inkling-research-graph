---
type: document
title: "musl - musl - an implementation of the standard library for Linux-based systems"
resource: https://git.musl-libc.org/cgit/musl/commit?id=39dfd58417ef642307d90306e1c7e50aaec5a35c
description: Findings from the retrieved public document.
source_sha256: c1d33b66dcda0f42b3a61767b53a8cf8675993947bd079005f59413e61e3f826
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- The musl commit addresses memory corruption in the regcomp regular expression compiler. [Primary source](https://git.musl-libc.org/cgit/musl/commit?id=39dfd58417ef642307d90306e1c7e50aaec5a35c)
- The commit explains that the parser used a raw byte value in place of the decoded character when handling an unexpected escape. [Primary source](https://git.musl-libc.org/cgit/musl/commit?id=39dfd58417ef642307d90306e1c7e50aaec5a35c)
