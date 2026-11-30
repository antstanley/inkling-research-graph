---
type: document
title: "regex in regex - Rust"
resource: https://docs.rs/regex/latest/regex/macro.regex.html
description: Findings from the retrieved public document.
source_sha256: c4d2aa63ee91bfeafef6698376c58b39bbba6474a3d7e85a343ab6c76f7f8700
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- The macro builds a reusable Regex from a string literal and stores it in a static so repeated calls generally reuse the compiled pattern. [Primary source](https://docs.rs/regex/latest/regex/macro.regex.html)
- An invalid pattern passed to the macro causes a panic the first time the regex is used. [Primary source](https://docs.rs/regex/latest/regex/macro.regex.html)
