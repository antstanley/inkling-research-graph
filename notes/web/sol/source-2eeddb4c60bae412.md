---
type: document
title: "Note: shared libraries that use stb_image.h fail on Ubuntu 16.04 with \"/usr/bin/ld: a.out: hidden symbol `__cpu_model' in /usr/lib/gcc/x86_64-linux-gnu/5/libgcc.a(cpuinfo.o) is ref"
resource: https://github.com/nothings/stb/issues/280
description: Findings from the retrieved public document.
source_sha256: 24aa7889fa30f10c16896c8ca5bf264d01704dd01eb72efea43bbda3de57f93c
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- The report describes a link failure on Ubuntu 16.04 beta 2 with GCC 5.3 when an executable links against a shared library that uses stb_image.h. [Primary source](https://github.com/nothings/stb/issues/280)
- The reported workaround skips GCC's runtime SSE2 check, assumes SSE2 is available on x64, and falls back to the non-SSE2 path on 32-bit x86. [Primary source](https://github.com/nothings/stb/issues/280)
