---
type: document
title: "N4189 - Generic Scope Guard and RAII Wrapper for the Standard Library"
resource: https://www.open-std.org/jtc1/sc22/wg21/docs/papers/2014/n4189
description: Findings from the retrieved public document.
source_sha256: 39e7d8efa85e739044f8470c073d166ffe3dde10ff7e3fc2a9cf5f12c218deef
reading_scope: Full extracted publisher body
reviewed_chunks: 3
---

## Extracted text segment 1

- N4189 proposes two C++ RAII wrappers that run a cleanup or completion routine at scope exit, with one wrapper managing a resource and the other managing only the routine. [Primary source](https://www.open-std.org/jtc1/sc22/wg21/docs/papers/2014/n4189)
- The proposal demonstrates unique_resource with integer file descriptors and FILE pointer handles. [Primary source](https://www.open-std.org/jtc1/sc22/wg21/docs/papers/2014/n4189)

## Extracted text segment 2

- The proposal defines scope_exit as a generic guard that runs a supplied cleanup function when the scope exits. [Primary source](https://www.open-std.org/jtc1/sc22/wg21/docs/papers/2014/n4189)
- The proposal defines unique_resource as a wrapper that ties cleanup of an operating system or platform handle to the wrapper's lifetime. [Primary source](https://www.open-std.org/jtc1/sc22/wg21/docs/papers/2014/n4189)

## Extracted text segment 3

- N4189 includes a test that expects a scoped cleanup callback to run once when invoked twice with the default mode. [Primary source](https://www.open-std.org/jtc1/sc22/wg21/docs/papers/2014/n4189)
- N4189 includes a test that expects releasing a scoped resource to return its stored value of 5 and leave the cleanup output empty. [Primary source](https://www.open-std.org/jtc1/sc22/wg21/docs/papers/2014/n4189)
