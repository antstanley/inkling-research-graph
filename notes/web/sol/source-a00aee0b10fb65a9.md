---
type: document
title: "Move assignment operator - cppreference.com"
resource: https://en.cppreference.com/cpp/language/move_operator
description: Findings from the retrieved public document.
source_sha256: 84539bdc8cec65496f3b2acb24f9e85c4cbe1db24a223ef7f66ea7af5a0e7c9f
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- C++ move assignment operators typically transfer resources from the source object to the destination. [Primary source](https://en.cppreference.com/cpp/language/move_operator)
- For a union, the compiler-generated move assignment operator copies the object's underlying representation. [Primary source](https://en.cppreference.com/cpp/language/move_operator)

## Extracted text segment 2

- In the C++ example, C's user-declared destructor prevents implicit move assignment, so assigning from an rvalue invokes copy assignment. [Primary source](https://en.cppreference.com/cpp/language/move_operator)
- The source lists C++ defect reports whose corrections apply retroactively to previously published standards. [Primary source](https://en.cppreference.com/cpp/language/move_operator)
