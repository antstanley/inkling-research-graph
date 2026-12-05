---
type: document
title: "#781123 - libexiv2-13: buffer overflow in RIFF video parser - Debian Bug report logs"
resource: https://bugs.debian.org/cgi-bin/bugreport.cgi?bug=781123
description: Findings from the retrieved public document.
source_sha256: c2efcf92df4b1973565dd57c2ad8bc9c1c782716d8731e2a64b34c71d74dec5f
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- The Debian bug report records a four-byte invalid write detected by Valgrind while Exiv2 parsed RIFF video metadata. [Primary source](https://bugs.debian.org/cgi-bin/bugreport.cgi?bug=781123)
- Debian closed the bug after upstream confirmed that Exiv2 disables video support by default for security reasons. [Primary source](https://bugs.debian.org/cgi-bin/bugreport.cgi?bug=781123)
