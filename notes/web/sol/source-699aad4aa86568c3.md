---
type: document
title: "Issue 2105: Inconsistent requirements on const_iterator's value_type"
resource: https://cplusplus.github.io/LWG/issue2105
description: Findings from the retrieved public document.
source_sha256: 0c53f236a627b082d3ac96e051d4f772c81063e3d3a0bf4a73a8968e5ff950a8
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- LWG issue 2105 identifies conflicting value type requirements for a container’s const iterator and const reverse iterator in the draft standard. [Primary source](https://cplusplus.github.io/LWG/issue2105)
- The issue explains that a reverse iterator takes its value type from the underlying iterator’s traits, so a const iterator and its reverse adapter share the same value type. [Primary source](https://cplusplus.github.io/LWG/issue2105)
