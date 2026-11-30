---
type: document
title: "std::iscntrl(std::locale) - cppreference.com"
resource: https://en.cppreference.com/cpp/locale/iscntrl
description: Findings from the retrieved public document.
source_sha256: 3503415283d9afc3c0e70f41941eab6289a673d9dab5bb422eec3d06b3f16a5a
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- The locale-aware overload of std::iscntrl uses the supplied locale's std::ctype facet to determine whether a character is a control character. [Primary source](https://en.cppreference.com/cpp/locale/iscntrl)
- The source's OS-specific example shows that std::iscntrl can return false for U+0094 in the C locale and true for the same character in en_US.UTF8. [Primary source](https://en.cppreference.com/cpp/locale/iscntrl)
