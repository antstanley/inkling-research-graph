---
type: document
title: "C++ named requirements: DefaultInsertable (since C++11) - cppreference.com"
resource: https://en.cppreference.com/cpp/named_req/DefaultInsertable
description: Findings from the retrieved public document.
source_sha256: 0e22de0ede16c939f7a2dc7500f298421978ac242b852b18d2fc544b4b314d57
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- DefaultInsertable requires the container's allocator to be able to construct an element in place without constructor arguments. [Primary source](https://en.cppreference.com/cpp/named_req/DefaultInsertable)
- The default allocator construction mechanism value-initializes the element. [Primary source](https://en.cppreference.com/cpp/named_req/DefaultInsertable)
