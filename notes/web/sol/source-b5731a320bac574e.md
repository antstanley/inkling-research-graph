---
type: document
title: "#785369 - imlib2: CVE-2016-3994: GIF loader: out-of-bounds read - Debian Bug report logs"
resource: https://bugs.debian.org/cgi-bin/bugreport.cgi?bug=785369
description: Findings from the retrieved public document.
source_sha256: 407cb7dabf2738420bef36dd8a28c2d9b3cf3903b36773173fc78f833629e0f3
reading_scope: Full extracted publisher body
reviewed_chunks: 3
---

## Extracted text segment 1

- Debian lists imlib2 1.4.8-1, 1.4.6-2+deb8u2, and 1.4.5-1+deb7u2 as releases that fix the GIF loader vulnerability. [Primary source](https://bugs.debian.org/cgi-bin/bugreport.cgi?bug=785369)
- The Debian bug report records one-byte reads outside allocated memory in the imlib2 GIF loader. [Primary source](https://bugs.debian.org/cgi-bin/bugreport.cgi?bug=785369)

## Extracted text segment 2

- The Valgrind trace reports an invalid one-byte read in Imlib2's GIF loader. [Primary source](https://bugs.debian.org/cgi-bin/bugreport.cgi?bug=785369)
- Debian's changelog lists a fix for the GIF loader out-of-bounds read, CVE-2016-3994, in imlib2 1.4.8-1. [Primary source](https://bugs.debian.org/cgi-bin/bugreport.cgi?bug=785369)

## Extracted text segment 3

- The Debian imlib2 changelog reports a fix for an out-of-bounds read in the GIF loader. [Primary source](https://bugs.debian.org/cgi-bin/bugreport.cgi?bug=785369)
- The Debian imlib2 changelog lists an integer overflow fix for CVE-2016-4024. [Primary source](https://bugs.debian.org/cgi-bin/bugreport.cgi?bug=785369)
