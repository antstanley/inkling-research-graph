---
type: document
title: "Using C++ in Mozilla code — Firefox Source Docs documentation"
resource: https://firefox-source-docs.mozilla.org/code-quality/coding-style/using_cxx_in_firefox_code.html
description: Findings from the retrieved public document.
source_sha256: 572d8cebcb29f6eb284a53ca2adc022e93f6a81d13585cd0d0ca3175c97f2709
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- Mozilla 147 made C++20 mode a requirement for building Mozilla. [Primary source](https://firefox-source-docs.mozilla.org/code-quality/coding-style/using_cxx_in_firefox_code.html)
- Some Mozilla containers expose STL-style iterators, so they can be used with STL algorithms and range-based for loops. [Primary source](https://firefox-source-docs.mozilla.org/code-quality/coding-style/using_cxx_in_firefox_code.html)

## Extracted text segment 2

- The guidelines describe a way to compare C++ object types at runtime by overriding a virtual classOf() method so each class returns a distinct identifier. [Primary source](https://firefox-source-docs.mozilla.org/code-quality/coding-style/using_cxx_in_firefox_code.html)
- The guidelines report that mixing bitfield types can prevent some compilers from packing the fields together, increasing the size of the struct. [Primary source](https://firefox-source-docs.mozilla.org/code-quality/coding-style/using_cxx_in_firefox_code.html)
