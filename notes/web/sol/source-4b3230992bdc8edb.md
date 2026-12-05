---
type: document
title: "GitHub - include-what-you-use/include-what-you-use: A tool for use with clang to analyze #includes in C and C++ source files · GitHub"
resource: https://github.com/include-what-you-use/include-what-you-use
description: Findings from the retrieved public document.
source_sha256: 19243d1c184882a974959dc1016c05fcb86d111227fc781e4d8cb0d5b7710b6a
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- The include-what-you-use rule calls for a C++ source file or its associated header to include the headers that declare the external symbols the source file uses. [Primary source](https://github.com/include-what-you-use/include-what-you-use)
- IWYU relies on Clang internals, and its maintainers regularly build it against Clang mainline to catch compatibility breaks. [Primary source](https://github.com/include-what-you-use/include-what-you-use)

## Extracted text segment 2

- The iwyu_tool.py script reads a compilation database to determine which source files to analyze. [Primary source](https://github.com/include-what-you-use/include-what-you-use)
- The fix_includes.py script automatically edits source files according to IWYU recommendations. [Primary source](https://github.com/include-what-you-use/include-what-you-use)
