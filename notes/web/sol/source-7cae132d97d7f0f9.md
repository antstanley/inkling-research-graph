---
type: document
title: "[cpp.include]"
resource: https://eel.is/c++draft/cpp.include
description: Findings from the retrieved public document.
source_sha256: 3014c82d9cbc6b9978d60ea411228b0cabd690e334a94fdf6e9910741bf10110
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- The preprocessor replaces an include directive with the full contents of the header or source file it identifies. [Primary source](https://eel.is/c++draft/cpp.include)
- A source file search falls back to a header search for the same character sequence if the implementation does not support that source file search or if it fails. [Primary source](https://eel.is/c++draft/cpp.include)
