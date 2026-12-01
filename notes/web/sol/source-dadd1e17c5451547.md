---
type: document
title: "C++ named requirements: TimedLockable (since C++11) - cppreference.com"
resource: https://en.cppreference.com/cpp/named_req/TimedLockable
description: Findings from the retrieved public document.
source_sha256: 64a14d77fe1ae38baf236b05786fe864991e2ee1991f38e40e3595d827aeeb6c
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- TimedLockable describes types that support timed, exclusive lock acquisition for execution agents such as threads, processes, and tasks. [Primary source](https://en.cppreference.com/cpp/named_req/TimedLockable)
- The try_lock_for operation waits for up to a relative duration, while try_lock_until waits up to a specified time point. Both return true if they acquire the lock and false otherwise. [Primary source](https://en.cppreference.com/cpp/named_req/TimedLockable)
