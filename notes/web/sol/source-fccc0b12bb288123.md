---
type: document
title: "Copy assignment operator - cppreference.com"
resource: https://en.cppreference.com/cpp/language/as_operator
description: Findings from the retrieved public document.
source_sha256: c0e8eed936d296f037e213aab08d15efa184bac6606d270004e9896a62c22825
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- If a class has no user-defined copy assignment operator, the compiler declares one as an inline public member. [Primary source](https://en.cppreference.com/cpp/language/as_operator)
- For non-union classes, implicitly defined copy assignment copies direct bases and non-static data members in their initialization order. [Primary source](https://en.cppreference.com/cpp/language/as_operator)

## Extracted text segment 2

- The listed C++ defect reports retroactively changed the behavior specified by previously published standards. [Primary source](https://en.cppreference.com/cpp/language/as_operator)
- CWG 1353 corrected C++98 to account for multidimensional array types when determining whether an implicitly declared copy assignment operator is undefined. [Primary source](https://en.cppreference.com/cpp/language/as_operator)
