---
type: document
title: "Full Disclosure: bugs in IJG jpeg6b & libjpeg-turbo"
resource: https://seclists.org/fulldisclosure/2013/Nov/83
description: Findings from the retrieved public document.
source_sha256: 1f35d4f3978d37659b32f3fa98c490f6a4338935e113ccb18d3cc4a636a82052
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- The report identifies uninitialized memory use during JPEG decoding in IJG jpeg6b and some derivatives, including libjpeg-turbo. [Primary source](https://seclists.org/fulldisclosure/2013/Nov/83)
- The report identifies a separate issue in libjpeg-turbo's Huffman table handling and recommends zeroing the affected table before use. [Primary source](https://seclists.org/fulldisclosure/2013/Nov/83)
