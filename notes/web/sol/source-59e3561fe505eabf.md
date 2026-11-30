---
type: document
title: "#772705 - libc6: buffer overflow in tzset - Debian Bug report logs"
resource: https://bugs.debian.org/cgi-bin/bugreport.cgi?bug=772705
description: Findings from the retrieved public document.
source_sha256: 2608d3de775d5009755cca49fc6a5f8d851caa2d7ec66e62b4f45b689a2c79a2
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- The Debian bug report cites Valgrind output showing invalid one-byte writes during time zone file parsing. [Primary source](https://bugs.debian.org/cgi-bin/bugreport.cgi?bug=772705)
- Debian lists glibc 2.19-13 as the version where the tzset buffer overflow was found and 2.22-1 as the fixed version. [Primary source](https://bugs.debian.org/cgi-bin/bugreport.cgi?bug=772705)
