---
type: document
title: "LazyLock in std::sync - Rust"
resource: https://doc.rust-lang.org/std/sync/struct.LazyLock.html
description: Findings from the retrieved public document.
source_sha256: a7dfa15ed20ce6c18ad01c3ec0f9fc3d812c5cc23cfda8d7f02e430a39634c26
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- Rust’s LazyLock initializes its value on first access. [Primary source](https://doc.rust-lang.org/std/sync/struct.LazyLock.html)
- If a LazyLock initializer panics, the lock is permanently poisoned, and subsequent dereferences or calls to force panic. [Primary source](https://doc.rust-lang.org/std/sync/struct.LazyLock.html)
