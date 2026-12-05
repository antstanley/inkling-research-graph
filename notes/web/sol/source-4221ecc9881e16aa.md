---
type: document
title: "Match in regex - Rust"
resource: https://docs.rs/regex/latest/regex/struct.Match.html
description: Findings from the retrieved public document.
source_sha256: a0cfeba679326837022ad141a3c039b672c1cda99ee584b12164e12c6263991f
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- A Rust regex match uses a half-open byte range with an inclusive start and an exclusive end. [Primary source](https://docs.rs/regex/latest/regex/struct.Match.html)
- The documentation guarantees that both match offsets fall on UTF-8 code point boundaries, so the match range can safely slice the original string. [Primary source](https://docs.rs/regex/latest/regex/struct.Match.html)
