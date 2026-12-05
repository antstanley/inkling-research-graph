---
type: document
title: "Precompiled Header and Modules Internals - Clang Contents Menu Expand Light mode Dark mode Auto light/dark mode"
resource: https://clang.llvm.org/docs/PCHInternals.html
description: Findings from the retrieved public document.
source_sha256: 881296af7efbd46c74abd0a1c5069b9ff4df072d95b3e81eab41d0ca00c4398e
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- Clang uses the same serialization mechanism for modules and precompiled headers, storing one abstract syntax tree file per module. [Primary source](https://clang.llvm.org/docs/PCHInternals.html)
- The Clang documentation reports that its Cocoa Hello World example loaded 20 of the 82,685 declarations stored in the precompiled header. [Primary source](https://clang.llvm.org/docs/PCHInternals.html)

## Extracted text segment 2

- Clang uses an on-disk hash table to find declaration IDs for a name in a given context, then deserializes the matching declarations. [Primary source](https://clang.llvm.org/docs/PCHInternals.html)
- Clang represents module dependencies as a directed acyclic graph of AST files and maps module-local entity IDs into a global ID space for the current translation unit. [Primary source](https://clang.llvm.org/docs/PCHInternals.html)
