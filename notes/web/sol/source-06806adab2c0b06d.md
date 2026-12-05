---
type: document
title: "C++ named requirements: AssociativeContainer - cppreference.com"
resource: https://en.cppreference.com/cpp/named_req/AssociativeContainer
description: Findings from the retrieved public document.
source_sha256: f3d724c4c46bc5e7f0cb71233546cda357091c650b7e965ee7b21ef400b2ddda
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- A C++ AssociativeContainer keeps elements ordered and provides fast lookup by key. [Primary source](https://en.cppreference.com/cpp/named_req/AssociativeContainer)
- The comparison relation of a C++ associative container must impose a strict weak ordering on its keys. [Primary source](https://en.cppreference.com/cpp/named_req/AssociativeContainer)

## Extracted text segment 2

- During a merge into a C++ associative container with unique keys, elements whose keys are equivalent to keys already in the destination stay in the source container. [Primary source](https://en.cppreference.com/cpp/named_req/AssociativeContainer)
- C++ associative container iterators traverse keys in non-descending order as defined by the comparison used to construct the container. [Primary source](https://en.cppreference.com/cpp/named_req/AssociativeContainer)
