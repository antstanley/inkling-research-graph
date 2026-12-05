---
type: document
title: "Introduction to the Clang AST - Clang Contents Menu Expand Light mode Dark mode Auto light/dark mode"
resource: https://clang.llvm.org/docs/IntroductionToTheClangAST.html
description: Findings from the retrieved public document.
source_sha256: cbd12395b3f7e7e105f96cc136a4fc1f7e361103d91d40a253b165ae19cc7926
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- Clang’s abstract syntax tree preserves parenthesized expressions and compile-time constants in unreduced form, which makes it suitable for refactoring tools. [Primary source](https://clang.llvm.org/docs/IntroductionToTheClangAST.html)
- Clang’s RecursiveASTVisitor traverses the syntax tree from TranslationUnitDecl using traversal rules specific to each node type. [Primary source](https://clang.llvm.org/docs/IntroductionToTheClangAST.html)
