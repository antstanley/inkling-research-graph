---
type: document
title: "When to use EPD Disaggregation for Multimodal Serving"
resource: https://docs.nvidia.com/dynamo/dev/digest/epd-disaggregation-multimodal.md
description: Findings from the retrieved public document.
source_sha256: f2c059d58b3f2603c480d1a411bd08aa6b17f9cb33eb1ec9fad8498de407b1be
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- NVIDIA Dynamo separates vision encoding from language model prefill and decoding so the stages can batch, schedule, and scale independently. [Primary source](https://docs.nvidia.com/dynamo/dev/digest/epd-disaggregation-multimodal.md)
- For requests with ten images and a 1,024-token output, NVIDIA reports that colocating separate encoder workers reduced time to first token by 58% compared with aggregated serving. [Primary source](https://docs.nvidia.com/dynamo/dev/digest/epd-disaggregation-multimodal.md)

## Extracted text segment 2

- The source reports that switching the active language-model weights from BF16 to NVFP4 raised colocated EPD goodput from 1.78x to 2.64x relative to aggregated serving, with the vision encoder kept in BF16. [Primary source](https://docs.nvidia.com/dynamo/dev/digest/epd-disaggregation-multimodal.md)
- Under sustained 50:50 text and image traffic, the source reports that encoder disaggregation reduced mean time to first token by 42.2% for text requests and 30.8% for image requests. [Primary source](https://docs.nvidia.com/dynamo/dev/digest/epd-disaggregation-multimodal.md)
