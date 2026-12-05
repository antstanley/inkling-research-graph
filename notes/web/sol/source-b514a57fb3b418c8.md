---
type: document
title: "Model Claim — AIBrix"
resource: https://aibrix.readthedocs.io/latest/features/model-serving/model-claim.html
description: Findings from the retrieved public document.
source_sha256: 44be092f4b36c7b1d75f1aa75d6fa10bb86a923b17bbda162af692e385cdf204
reading_scope: Full extracted publisher body
reviewed_chunks: 4
---

## Extracted text segment 1

- ModelClaim lets multiple models share GPUs by running each model in a separate engine process and routing requests by model name. [Primary source](https://aibrix.readthedocs.io/latest/features/model-serving/model-claim.html)
- The guide reports testing ModelClaim with vLLM on NVIDIA H20 GPUs at tensor parallelism levels 1 and 2 within a single Pod. [Primary source](https://aibrix.readthedocs.io/latest/features/model-serving/model-claim.html)

## Extracted text segment 2

- For claims of equal priority that compete for a Pod, the controller admits them in creation order and uses the claim name to break ties. [Primary source](https://aibrix.readthedocs.io/latest/features/model-serving/model-claim.html)
- The controller and runtime cap each engine’s KV cache limit at the block pool capacity reported at startup. [Primary source](https://aibrix.readthedocs.io/latest/features/model-serving/model-claim.html)

## Extracted text segment 3

- AIBrix configures a pool’s sleep policy through a JSON annotation on its Deployment, and the policy applies to every model in the pool. [Primary source](https://aibrix.readthedocs.io/latest/features/model-serving/model-claim.html)
- AIBrix runs each engine in a separate process, so an engine crash leaves the other engines running. [Primary source](https://aibrix.readthedocs.io/latest/features/model-serving/model-claim.html)

## Extracted text segment 4

- The ModelClaim runtime agent exports metrics for GPU memory retained by sleeping engines and for the duration of sleep and wake operations. [Primary source](https://aibrix.readthedocs.io/latest/features/model-serving/model-claim.html)
- The ModelClaim gateway routes requests only to Pods in the Ready state. [Primary source](https://aibrix.readthedocs.io/latest/features/model-serving/model-claim.html)
