---
type: document
title: "catch_unwind in std::panic - Rust"
resource: https://doc.rust-lang.org/std/panic/fn.catch_unwind.html
description: Findings from the retrieved public document.
source_sha256: efbea0897725651766d59b0d7ec9f1fc4bb4067a5092a350a995464236ff78b5
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- Rust’s catch_unwind runs a closure and returns the original panic payload in Err if the closure panics by unwinding. [Primary source](https://doc.rust-lang.org/std/panic/fn.catch_unwind.html)
- If a custom panic hook is installed, it runs before unwinding begins. [Primary source](https://doc.rust-lang.org/std/panic/fn.catch_unwind.html)
