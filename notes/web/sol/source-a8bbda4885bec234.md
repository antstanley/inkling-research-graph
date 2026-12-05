---
type: document
title: "C++ named requirements: LegacyInputIterator - cppreference.com"
resource: https://en.cppreference.com/cpp/named_req/InputIterator
description: Findings from the retrieved public document.
source_sha256: e1e57e257fdd44727bcf87591db278bc847467cba9467001cfb6090d8a9bead1
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- LegacyInputIterator supports single-pass traversal because advancing an iterator can invalidate copies of its previous position. [Primary source](https://en.cppreference.com/cpp/named_req/InputIterator)
- Dereferencing an input iterator that falls outside the LegacyForwardIterator category can yield a proxy object or a copy of the element value. [Primary source](https://en.cppreference.com/cpp/named_req/InputIterator)
