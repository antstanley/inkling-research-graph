---
type: document
title: "Move constructors - cppreference.com"
resource: https://en.cppreference.com/cpp/language/move_constructor
description: Findings from the retrieved public document.
source_sha256: 048f8c3c83bdf71f99e10b29a31b5709effb34b1589a27d7759a9030fc609996
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- C++ move constructors typically transfer resources from the source object and leave it in a valid but potentially unspecified state. [Primary source](https://en.cppreference.com/cpp/language/move_constructor)
- An implicitly defined move constructor for a union copies the union's object representation. [Primary source](https://en.cppreference.com/cpp/language/move_constructor)

## Extracted text segment 2

- The listed defect reports retroactively changed the behavior specified by earlier C++ standards. [Primary source](https://en.cppreference.com/cpp/language/move_constructor)
- Under CWG 2094, a volatile subobject leaves the triviality of a defaulted move constructor unchanged. [Primary source](https://en.cppreference.com/cpp/language/move_constructor)
