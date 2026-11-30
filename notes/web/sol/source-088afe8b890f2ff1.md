---
type: document
title: "std::bad_exception - cppreference.com"
resource: https://en.cppreference.com/cpp/error/bad_exception
description: Findings from the retrieved public document.
source_sha256: 3bafcccfdd4201fbab44d72e80d047c1f69cf217e481adc516f77ff558e60c86
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- Since C++11, if std::current_exception copies a caught exception and the copy constructor throws, the resulting std::exception_ptr holds a std::bad_exception. [Primary source](https://en.cppreference.com/cpp/error/bad_exception)
- Starting in C++26, every member function of std::bad_exception is constexpr. [Primary source](https://en.cppreference.com/cpp/error/bad_exception)
