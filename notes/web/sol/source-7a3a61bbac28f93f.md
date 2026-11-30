---
type: document
title: "Annotating JavaScript for the Closure Compiler | Google for Developers"
resource: https://developers.google.com/closure/compiler/docs/js-for-compiler
description: Findings from the retrieved public document.
source_sha256: f99c73b020ee1052f704dc5f94697e13d1bdb6bb7497ea1e5550f17fa89ffec7
reading_scope: Full extracted publisher body
reviewed_chunks: 3
---

## Extracted text segment 1

- The Closure Compiler reads JavaScript type information from JSDoc comments to optimize code and warn about potential errors. [Primary source](https://developers.google.com/closure/compiler/docs/js-for-compiler)
- The Closure Compiler supports generic types through the @template annotation on constructors and interface declarations. [Primary source](https://developers.google.com/closure/compiler/docs/js-for-compiler)

## Extracted text segment 2

- Closure Compiler's @record annotation defines a structural interface that classes and object literals can implement implicitly by providing the required members. [Primary source](https://developers.google.com/closure/compiler/docs/js-for-compiler)
- Closure Compiler enforces invariance for generic types, so a subtype relationship between type arguments does not make the corresponding generic types interchangeable. [Primary source](https://developers.google.com/closure/compiler/docs/js-for-compiler)

## Extracted text segment 3

- A subtype can fix its supertype’s template parameter to a concrete type or pass through its own template parameter. [Primary source](https://developers.google.com/closure/compiler/docs/js-for-compiler)
- A @template annotation declares a type parameter for a generic function or method. [Primary source](https://developers.google.com/closure/compiler/docs/js-for-compiler)
