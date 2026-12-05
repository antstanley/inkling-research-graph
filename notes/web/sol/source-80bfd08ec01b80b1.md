---
type: document
title: "C++ named requirements: TimedMutex (since C++11) - cppreference.com"
resource: https://en.cppreference.com/cpp/named_req/TimedMutex
description: Findings from the retrieved public document.
source_sha256: b7181dbd302294ab757faf2cafda8a61083c235c30c891c03ee318e2aedd759b
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- The C++ TimedMutex requirements add inter-thread synchronization to the TimedLockable requirements. [Primary source](https://en.cppreference.com/cpp/named_req/TimedMutex)
- A successful try_lock_for call synchronizes with prior unlock operations on the same mutex. [Primary source](https://en.cppreference.com/cpp/named_req/TimedMutex)
