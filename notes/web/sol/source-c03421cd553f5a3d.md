---
type: document
title: "Floating point exceptions · Issue #181 · nlohmann/json · GitHub"
resource: https://github.com/nlohmann/json/issues/181
description: Findings from the retrieved public document.
source_sha256: b97ed40358ad857ef2061bb15f17c80d8718cea6de8f556960dbd4e5eafe72ab
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- The report says the JSON parser’s precision check can raise an unhandled floating-point exception during numeric conversion. [Primary source](https://github.com/nlohmann/json/issues/181)
- The reporter observed the exception when a commercial program loaded the DLL, while a separate test application processed the same input without the exception. [Primary source](https://github.com/nlohmann/json/issues/181)

## Extracted text segment 2

- The discussion identifies JSON parsing and floating-point-to-integer conversions in get() as operations that can raise hardware exceptions when the caller has unmasked them. [Primary source](https://github.com/nlohmann/json/issues/181)
- The discussion records that a warning about floating-point exceptions was added to the library's README. [Primary source](https://github.com/nlohmann/json/issues/181)
