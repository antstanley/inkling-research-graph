---
type: document
title: "ThreadSafetyAnnotation - GCC Wiki"
resource: https://gcc.gnu.org/wiki/ThreadSafetyAnnotation
description: Findings from the retrieved public document.
source_sha256: e5555c08a98a7271af0d8d27178738b20880061bd5f1eaed9446a09d2eda15a9
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- Annotalysis uses C/C++ lock annotations in a GCC pass to warn about synchronization policy violations that could lead to race conditions or deadlocks. [Primary source](https://gcc.gnu.org/wiki/ThreadSafetyAnnotation)
- The project was working to embed annotations in binaries using DWARF so other static and dynamic analysis tools could use them. [Primary source](https://gcc.gnu.org/wiki/ThreadSafetyAnnotation)
