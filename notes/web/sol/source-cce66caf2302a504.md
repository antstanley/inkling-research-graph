---
type: document
title: "model: Add PaddleOCR-VL model support by megemini · Pull Request #18825 · ggml-org/llama.cpp · GitHub"
resource: https://github.com/ggml-org/llama.cpp/pull/18825
description: Findings from the retrieved public document.
source_sha256: ccf05ce014f67cbd148d896b621a50659f2c6f52cbff3c0590a7510e2007303a
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- The llama.cpp change adds PaddleOCR-VL support and demonstrates text recognition on a receipt and table recognition on a separate image. [Primary source](https://github.com/ggml-org/llama.cpp/pull/18825)
- The implementation discussion identifies mrope and rope_sections as requirements for PaddleOCR-VL. [Primary source](https://github.com/ggml-org/llama.cpp/pull/18825)

## Extracted text segment 2

- A PaddleOCR-VL-1.5 user reported a tokenizer error when submitting a second image in the same chat after OCR completed on the first. [Primary source](https://github.com/ggml-org/llama.cpp/pull/18825)
- A respondent said batch OCR was unsupported and advised sending one image per llama-server OCR call. [Primary source](https://github.com/ggml-org/llama.cpp/pull/18825)
