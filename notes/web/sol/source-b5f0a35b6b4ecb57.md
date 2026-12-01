---
type: document
title: "C++ named requirements: ValueSwappable (since C++11) - cppreference.com"
resource: https://en.cppreference.com/cpp/named_req/ValueSwappable
description: Findings from the retrieved public document.
source_sha256: 010f3d453642de09c53a5a591749eb30c46f39f1d451319c308809f2b35cf9d2
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- A type meets the C++ ValueSwappable requirement if it satisfies LegacyIterator and every dereferenceable object of that type yields a value that satisfies Swappable. [Primary source](https://en.cppreference.com/cpp/named_req/ValueSwappable)
- ValueSwappable uses an unqualified swap call on the dereferenced values with both std::swap and user-defined swap functions visible. [Primary source](https://en.cppreference.com/cpp/named_req/ValueSwappable)
