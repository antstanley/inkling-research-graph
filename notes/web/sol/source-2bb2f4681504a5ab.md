---
type: document
title: "Function template - cppreference.com"
resource: https://en.cppreference.com/cpp/language/function_template
description: Findings from the retrieved public document.
source_sha256: 1e9af91ecc59693454c6fff84c1655ca4d246865ea0880aeaebf7567bfa78c6d
reading_scope: Full extracted publisher body
reviewed_chunks: 4
---

## Extracted text segment 1

- A C++ function template describes a family of functions. [Primary source](https://en.cppreference.com/cpp/language/function_template)
- In C++20, an abbreviated function template adds one template parameter for each placeholder in its function parameter list. [Primary source](https://en.cppreference.com/cpp/language/function_template)

## Extracted text segment 2

- The compiler can infer missing template arguments from the arguments passed in a function call. [Primary source](https://en.cppreference.com/cpp/language/function_template)
- A function template is removed from the overload set if substitution fails. [Primary source](https://en.cppreference.com/cpp/language/function_template)

## Extracted text segment 3

- In a function call, C++ template partial ordering compares only parameters with explicit call arguments. [Primary source](https://en.cppreference.com/cpp/language/function_template)
- Overload resolution considers non-template functions and primary function templates. If a primary template wins, the compiler then examines its specializations. [Primary source](https://en.cppreference.com/cpp/language/function_template)

## Extracted text segment 4

- In the source's unqualified call example, argument-dependent lookup adds the later-declared pointer overload to the candidate list, and overload resolution selects it as the better match. [Primary source](https://en.cppreference.com/cpp/language/function_template)
- In the source's final example, the explicit specialization belongs to the pointer overload and is called after overload resolution selects that primary template. [Primary source](https://en.cppreference.com/cpp/language/function_template)
