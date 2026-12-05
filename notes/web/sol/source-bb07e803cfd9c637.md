---
type: document
title: "Deploy Multilingual LLMs with NVIDIA NIM | NVIDIA Technical Blog"
resource: https://developer.nvidia.com/blog/deploy-multilingual-llms-with-nvidia-nim
description: Findings from the retrieved public document.
source_sha256: 3cb65bd0a7ed30ffe50c3d5755c19f4a11630a97d9cd1c9ad3d74de5279a90e7
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- NVIDIA NIM serves Chinese and Hindi LoRA adapters using one shared Llama 3 8B Instruct base model. [Primary source](https://developer.nvidia.com/blog/deploy-multilingual-llms-with-nvidia-nim)
- NVIDIA NIM selects the language adapter for an inference request using the LoRA model name supplied in the request. [Primary source](https://developer.nvidia.com/blog/deploy-multilingual-llms-with-nvidia-nim)

## Extracted text segment 2

- NVIDIA says a single base NIM can serve hundreds of LoRA adapters and dynamically select the adapter for the relevant language. [Primary source](https://developer.nvidia.com/blog/deploy-multilingual-llms-with-nvidia-nim)
- The source shows a LangChain integration that uses ChatNVIDIA to send a Chinese-language prompt to a locally hosted NIM. [Primary source](https://developer.nvidia.com/blog/deploy-multilingual-llms-with-nvidia-nim)
