---
type: document
title: "Support for iterator-range parsing · Issue #290 · nlohmann/json · GitHub"
resource: https://github.com/nlohmann/json/issues/290
description: Findings from the retrieved public document.
source_sha256: 860092ca1acc58635a29331b73e9498d2913dd3ca24e891f00843063b1fdd8f6
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- The proposed iterator-range overload would let callers parse JSON directly from a byte buffer without converting it to a string. [Primary source](https://github.com/nlohmann/json/issues/290)
- The prototype checked for random-access iterators, but the discussion clarified that random access alone cannot guarantee contiguous storage. [Primary source](https://github.com/nlohmann/json/issues/290)
