---
type: document
title: "Introduction to ggml"
resource: https://huggingface.co/blog/introduction-to-ggml
description: Findings from the retrieved public document.
source_sha256: b70f90086e540cd66cf36cba159ded04de0ad981b9dab55ca8ea759b00ada6bc
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- ggml is a machine learning library written in C and C++ for Transformer inference. [Primary source](https://huggingface.co/blog/introduction-to-ggml)
- The ggml scheduler lets multiple backends work concurrently and can assign operations that the GPU does not support to the CPU. [Primary source](https://huggingface.co/blog/introduction-to-ggml)

## Extracted text segment 2

- In ggml, the computational graph determines the order in which the backend executes operations. [Primary source](https://huggingface.co/blog/introduction-to-ggml)
- The backend example copies the output tensor from the device buffer to RAM before printing its values. [Primary source](https://huggingface.co/blog/introduction-to-ggml)
