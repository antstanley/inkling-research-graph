---
type: document
title: "Function declaration - cppreference.com"
resource: https://en.cppreference.com/cpp/language/function
description: Findings from the retrieved public document.
source_sha256: fb56b73cdab329e057f2d3bae61debce5473d5cf0d312177f92c399391ebc365
reading_scope: Full extracted publisher body
reviewed_chunks: 4
---

## Extracted text segment 1

- A C++ function declaration introduces the function's name and type. [Primary source](https://en.cppreference.com/cpp/language/function)
- When a C++ function uses auto without a trailing return type, the compiler can infer its return type from the operand of a return statement. [Primary source](https://en.cppreference.com/cpp/language/function)

## Extracted text segment 2

- Since C++20, a function declaration with an auto or concept-constrained auto parameter declares an abbreviated function template. [Primary source](https://en.cppreference.com/cpp/language/function)
- C++ treats a single unnamed non-object parameter of type void as an empty parameter list. [Primary source](https://en.cppreference.com/cpp/language/function)

## Extracted text segment 3

- C++ performs overload resolution before checking whether the selected function is deleted. Selecting a deleted overload makes the program ill-formed. [Primary source](https://en.cppreference.com/cpp/language/function)
- A C++ postcondition applies when a function returns normally. A named result binding denotes the object or reference returned by that call. [Primary source](https://en.cppreference.com/cpp/language/function)

## Extracted text segment 4

- The source lists behavior-changing defect reports that apply retroactively to published C++ standards. [Primary source](https://en.cppreference.com/cpp/language/function)
- CWG 1877 clarifies that a bare return statement in a C++14 function with a deduced return type leads to deduction of void. [Primary source](https://en.cppreference.com/cpp/language/function)
