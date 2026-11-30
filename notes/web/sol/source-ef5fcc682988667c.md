---
type: document
title: "std::unexpected - cppreference.com"
resource: https://en.cppreference.com/cpp/error/unexpected
description: Findings from the retrieved public document.
source_sha256: b2dd565137725b0c00aff2fb35951e49c53e86c15b27b05b1c495a55989a7d63
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- The C++ runtime calls std::unexpected when an exception escapes a function whose dynamic exception specification disallows that exception type. [Primary source](https://en.cppreference.com/cpp/error/unexpected)
- The default handler invoked by std::unexpected calls std::terminate. [Primary source](https://en.cppreference.com/cpp/error/unexpected)
