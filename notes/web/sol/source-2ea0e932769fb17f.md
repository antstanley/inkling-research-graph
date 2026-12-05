---
type: document
title: "AI Engine Runtime — AIBrix"
resource: https://aibrix.readthedocs.io/latest/features/model-serving/runtime.html
description: Findings from the retrieved public document.
source_sha256: 766585f1228541668f3e225b00a6a42cafe88d74b0c7dffeb972e4f99229201c
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- The AI Engine Runtime provides a stable HTTP API to the AIBrix control plane and usually runs alongside the inference engine in the same pod. [Primary source](https://aibrix.readthedocs.io/latest/features/model-serving/runtime.html)
- The runtime preserves the original engine metrics and publishes an additional copy under an engine-neutral name for each metric covered by a standardization rule. [Primary source](https://aibrix.readthedocs.io/latest/features/model-serving/runtime.html)

## Extracted text segment 2

- The AI Engine Runtime can download models from HuggingFace, S3, TOS, and GCS. [Primary source](https://aibrix.readthedocs.io/latest/features/model-serving/runtime.html)
- The runtime exposes standardized inference engine metrics in Prometheus format through its metrics endpoint. [Primary source](https://aibrix.readthedocs.io/latest/features/model-serving/runtime.html)
