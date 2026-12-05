---
type: document
title: "Lora Dynamic Loading — AIBrix"
resource: https://aibrix.readthedocs.io/latest/features/model-serving/lora-dynamic-loading.html
description: Findings from the retrieved public document.
source_sha256: ad6f404188fed38f8805d63fd02a6efdada689259437fac9036b95b421111b69
reading_scope: Full extracted publisher body
reviewed_chunks: 3
---

## Extracted text segment 1

- Dynamic LoRA loading lets different tasks share a base model and load lightweight adapters as needed. [Primary source](https://aibrix.readthedocs.io/latest/features/model-serving/lora-dynamic-loading.html)
- The ModelAdapter controller marks an adapter Running once it is loaded on at least one pod and both the Kubernetes Service and EndpointSlice exist. [Primary source](https://aibrix.readthedocs.io/latest/features/model-serving/lora-dynamic-loading.html)

## Extracted text segment 2

- The AIBrix controller tries the next candidate pod during the same reconciliation if an adapter load fails or the current pod is still in backoff. [Primary source](https://aibrix.readthedocs.io/latest/features/model-serving/lora-dynamic-loading.html)
- vLLM can batch requests that use different LoRA adapters together. [Primary source](https://aibrix.readthedocs.io/latest/features/model-serving/lora-dynamic-loading.html)

## Extracted text segment 3

- AIBrix supports loading LoRA adapters from private storage, including AWS S3, Google Cloud Storage, and Volcano Engine TOS. [Primary source](https://aibrix.readthedocs.io/latest/features/model-serving/lora-dynamic-loading.html)
- The AIBrix runtime sidecar downloads private adapter artifacts locally and passes their local paths to the inference engine. [Primary source](https://aibrix.readthedocs.io/latest/features/model-serving/lora-dynamic-loading.html)
