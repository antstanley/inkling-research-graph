---
type: document
title: "Bug #1568899 “ld: a.out: hidden symbol `__cpu_model' in /usr/lib...” : Bugs : gcc-5 package : Ubuntu"
resource: https://bugs.launchpad.net/ubuntu/+source/gcc-5/+bug/1568899
description: Findings from the retrieved public document.
source_sha256: f7ea1f4c7a9db17f9db7ff121f490f4328da6205b7e709d93d3a4f1b6b2e3d8f
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- The bug report identifies a g++ linking regression on Ubuntu 16.04 beta 2 compared with Ubuntu 15.10 and earlier. [Primary source](https://bugs.launchpad.net/ubuntu/+source/gcc-5/+bug/1568899)
- The GCC Bugzilla discussion attributes a CPU initialization failure during relocation of a position-independent executable to its .got.plt section still awaiting an update. [Primary source](https://bugs.launchpad.net/ubuntu/+source/gcc-5/+bug/1568899)

## Extracted text segment 2

- The GCC patch uses a libgcc.so linker script to resolve two CPU detection symbols to hidden definitions in libgcc.a while preserving binary compatibility. [Primary source](https://bugs.launchpad.net/ubuntu/+source/gcc-5/+bug/1568899)
- Matthias Klose flagged that backporting the patch could introduce dependencies on symbols absent from other GCC 5 builds. [Primary source](https://bugs.launchpad.net/ubuntu/+source/gcc-5/+bug/1568899)
