---
type: document
title: "std::hash - cppreference.com"
resource: https://cppreference.com/cpp/utility/hash
description: Findings from the retrieved public document.
source_sha256: 4fb2fa3a367f9262da44c64cdf485ca200fd9da0cf4fd66932b70a6d12b0432c
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- C++ unordered associative containers use std::hash specializations as their default hash functions. [Primary source](https://cppreference.com/cpp/utility/hash)
- For a const char pointer, std::hash hashes the memory address held by the pointer. [Primary source](https://cppreference.com/cpp/utility/hash)

## Extracted text segment 2

- The source lists C++11 defect reports that retroactively added missing std::hash specializations for extended integer types, enumerations, and std::nullptr_t. [Primary source](https://cppreference.com/cpp/utility/hash)
- The source lists LWG 2543 as a retroactive C++11 correction that made std::hash SFINAE-friendly. [Primary source](https://cppreference.com/cpp/utility/hash)
