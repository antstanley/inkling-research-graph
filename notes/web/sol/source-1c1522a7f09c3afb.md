---
type: document
title: "Embeddings API - Jina AI"
resource: https://jina.ai/embeddings/
description: Findings from the retrieved public document.
source_sha256: d57b622db870704162f6fbcccfc10419c753268f7ca1484910e5459f6cb9534e
reading_scope: Full extracted publisher body
reviewed_chunks: 3
---

## Extracted text segment 1

- Jina's Embeddings API maps text and images to fixed-length vectors. [Primary source](https://jina.ai/embeddings/)
- Jina reports training only the components that connect the modality encoders to the text model, accounting for 0.35% of the joint model's weights. [Primary source](https://jina.ai/embeddings/)

## Extracted text segment 2

- Jina trains its v5 text embedding models by distilling embeddings from a larger teacher model, then training task-specific LoRA adapters while keeping the backbone frozen. [Primary source](https://jina.ai/embeddings/)
- Jina reports that its v5 text-small model averages 67.0 across MMTEB tasks and 71.7 on English MTEB. [Primary source](https://jina.ai/embeddings/)

## Extracted text segment 3

- Jina says its serverless architecture offloads some models during low usage, so the first request must reactivate the model. [Primary source](https://jina.ai/embeddings/)
- Jina says its Embeddings and Reranker APIs group inputs internally by token count to improve GPU utilization. [Primary source](https://jina.ai/embeddings/)
