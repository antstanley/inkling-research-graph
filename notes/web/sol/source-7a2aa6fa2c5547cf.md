---
type: document
title: "stb_image.h doesn't compile on Fedora because of a missing intrinsic · Issue #410 · nothings/stb · GitHub"
resource: https://github.com/nothings/stb/issues/410
description: Findings from the retrieved public document.
source_sha256: bc9d06c5fbdcb364444c37d74e27a085fc402a88765ed3109022097af76786b8
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- The report describes a 64-bit Fedora build of stb_image that failed to compile because GCC could not resolve the __builtin_cpu_supports intrinsic. [Primary source](https://github.com/nothings/stb/issues/410)
- The thread identifies removal of runtime SSE2 detection on GCC as the intended fix. [Primary source](https://github.com/nothings/stb/issues/410)
