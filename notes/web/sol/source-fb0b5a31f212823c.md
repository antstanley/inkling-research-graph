---
type: document
title: "Issue 2170: Aggregates cannot be DefaultConstructible"
resource: https://cplusplus.github.io/LWG/issue2170
description: Findings from the retrieved public document.
source_sha256: 67fede55ad84621a80bc2a5bc3735dd1f05733988145382033d9c39dbd583f3b
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- LWG issue 2170 explains that prioritizing aggregate initialization in the list-initialization rules excluded aggregate types from the formal DefaultConstructible requirements. [Primary source](https://cplusplus.github.io/LWG/issue2170)
- The proposed resolution allows either value-initialization or aggregate initialization for empty brace initialization under the DefaultConstructible requirements. [Primary source](https://cplusplus.github.io/LWG/issue2170)
