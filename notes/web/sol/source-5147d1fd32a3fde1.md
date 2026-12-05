---
type: document
title: "61309 – cilk-plus tests fail with: hidden symbol `__cpu_model' in /x/gcc/testsuite/g++/../../libgcc.a(cpuinfo.o) is referenced by DSO"
resource: https://gcc.gnu.org/bugzilla/show_bug.cgi?id=61309
description: Findings from the retrieved public document.
source_sha256: a6fcaf15c653c22fc8f1eac956e051da10f6481602fc5c8bf92070e99843daee
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- The GCC bug report describes Cilk Plus tests on DragonFlyBSD failing at link time because a shared object referenced the hidden __cpu_model symbol. [Primary source](https://gcc.gnu.org/bugzilla/show_bug.cgi?id=61309)
- John Marino reported that hidden-symbol errors for __cpu_model persisted after he added t-freebsd to DragonFly's libgcc build configuration. [Primary source](https://gcc.gnu.org/bugzilla/show_bug.cgi?id=61309)
