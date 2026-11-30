---
type: document
title: "std::exception::operator= - cppreference.com"
resource: https://en.cppreference.com/cpp/error/exception/operator%3D
description: Findings from the retrieved public document.
source_sha256: 8cbb9335bf743de7f73401cbdd7e501f1b429bf9980f20cb7744b17be8dc13fd
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- After copy assignment between two objects whose dynamic type is std::exception, their what() strings compare equal. [Primary source](https://en.cppreference.com/cpp/error/exception/operator%3D)
- The std::exception copy assignment operator is declared noexcept starting in C++11 and becomes constexpr in C++26. [Primary source](https://en.cppreference.com/cpp/error/exception/operator%3D)
