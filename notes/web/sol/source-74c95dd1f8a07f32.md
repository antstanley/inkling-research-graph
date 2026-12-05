---
type: document
title: "LTO Visibility - Clang Contents Menu Expand Light mode Dark mode Auto light/dark mode"
resource: https://clang.llvm.org/docs/LTOVisibility.html
description: Findings from the retrieved public document.
source_sha256: 35d074413e40a0e16c6dac302bda42174cf85f6a5f8d9bed06d6563e78438193
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- The compiler uses a class’s LTO visibility to decide whether whole-program devirtualization and control flow integrity apply to that class. [Primary source](https://clang.llvm.org/docs/LTOVisibility.html)
- A class defined in a translation unit compiled without LTO receives public LTO visibility regardless of its object file visibility, linkage, or other attributes. [Primary source](https://clang.llvm.org/docs/LTOVisibility.html)
