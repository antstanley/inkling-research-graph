---
type: document
title: "Multilib - Clang Contents Menu Expand Light mode Dark mode Auto light/dark mode"
resource: https://clang.llvm.org/docs/Multilib.html
description: Findings from the retrieved public document.
source_sha256: e8e51fa85dbc9b7841990db475a224788b6d454fe4da3cd8f59c17d74531a590
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- Clang multilib uses compiler options to automatically select suitable header and library directories for cross-compilation. [Primary source](https://clang.llvm.org/docs/Multilib.html)
- Clang considers a multilib variant a match when the generated flags include every flag specified for that variant. [Primary source](https://clang.llvm.org/docs/Multilib.html)

## Extracted text segment 2

- The design calls for multilib configurations to reuse the Clang driver's detection of architectural features from command line options. [Primary source](https://clang.llvm.org/docs/Multilib.html)
- The design calls for keeping the additional API surface small by defining it in relation to existing APIs where possible. [Primary source](https://clang.llvm.org/docs/Multilib.html)
