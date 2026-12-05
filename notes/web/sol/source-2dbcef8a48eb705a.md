---
type: document
title: "clang-tidy - bugprone-string-integer-assignment - Extra Clang Tools Contents Menu Expand Light mode Dark mode Auto light/dark mode"
resource: https://clang.llvm.org/extra/clang-tidy/checks/bugprone/string-integer-assignment.html
description: Findings from the retrieved public document.
source_sha256: 5727846d8b97c0b7192c6a4e5ec20b70f667e7392c5713b71f631adb91d5054c
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- The check flags assignments of integers to std::basic_string objects, including std::string and std::wstring. [Primary source](https://clang.llvm.org/extra/clang-tidy/checks/bugprone/string-integer-assignment.html)
- Implicit conversion from a numeric type to the string's character type allows the single-character assignment operator to accept an integer. [Primary source](https://clang.llvm.org/extra/clang-tidy/checks/bugprone/string-integer-assignment.html)
