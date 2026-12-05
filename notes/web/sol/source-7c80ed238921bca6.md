---
type: document
title: "Dependent names - cppreference.com"
resource: https://en.cppreference.com/cpp/language/dependent_name
description: Findings from the retrieved public document.
source_sha256: 14edcab17d88ef03dd4ac4c573aa0de8ca767442b5f399fd4f36e656740b3374
reading_scope: Full extracted publisher body
reviewed_chunks: 3
---

## Extracted text segment 1

- C++ resolves and binds non-dependent names when it processes the template definition. [Primary source](https://en.cppreference.com/cpp/language/dependent_name)
- C++ defers lookup of dependent names in a template until the template arguments are known. [Primary source](https://en.cppreference.com/cpp/language/dependent_name)

## Extracted text segment 2

- A C++ cast expression is type-dependent when its target type is dependent. [Primary source](https://en.cppreference.com/cpp/language/dependent_name)
- C++ resolves and binds members of unknown specialization when the template is instantiated. [Primary source](https://en.cppreference.com/cpp/language/dependent_name)

## Extracted text segment 3

- In a C++ template declaration or definition, typename marks a qualified dependent name outside the current instantiation as a type when the context and prior declarations leave it ambiguous. [Primary source](https://en.cppreference.com/cpp/language/dependent_name)
- In a C++ template definition, the template disambiguator tells the parser to treat a dependent member name as a template and interpret the following less-than sign as the start of a template argument list. [Primary source](https://en.cppreference.com/cpp/language/dependent_name)
