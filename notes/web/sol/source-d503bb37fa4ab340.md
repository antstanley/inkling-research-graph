---
type: document
title: "ASTImporter: Merging Clang ASTs - Clang Contents Menu Expand Light mode Dark mode Auto light/dark mode"
resource: https://clang.llvm.org/docs/LibASTImporter.html
description: Findings from the retrieved public document.
source_sha256: 1031fbacccf56168c81e7554996aa7b462074b37f04e1804fa9436c7b87104ab
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- Clang’s ASTImporter copies types and declarations between AST contexts. [Primary source](https://clang.llvm.org/docs/LibASTImporter.html)
- The importer checks existing definitions for structural equivalence to avoid duplicating nodes when merging ASTs. [Primary source](https://clang.llvm.org/docs/LibASTImporter.html)

## Extracted text segment 2

- Clang's AST importer propagates a dependency's import error to the node that requires that dependency. [Primary source](https://clang.llvm.org/docs/LibASTImporter.html)
- Clang's -ast-merge option imports top-level nodes from a serialized source AST into the destination AST. [Primary source](https://clang.llvm.org/docs/LibASTImporter.html)
