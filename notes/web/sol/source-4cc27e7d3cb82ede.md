---
type: document
title: "MiniMax M3 NVFP4 | NVIDIA Dynamo Documentation"
resource: https://docs.nvidia.com/dynamo/dev/recipes/minimax-m3
description: Findings from the retrieved public document.
source_sha256: 6c7365592062edc2ec0c330c666e00c8897859bdd38f05895a047c0a6591ce7d
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- The recipe covers serving MiniMax M3 NVFP4 on GB200 with Dynamo and vLLM, either in an aggregated deployment or with separate prefill and decode workers. [Primary source](https://docs.nvidia.com/dynamo/dev/recipes/minimax-m3)
- The source reports median time to first token of 765 ms for aggregated serving and 1,886 ms for disaggregated serving on a 15% agentic workload subset using synthetic acceptance. [Primary source](https://docs.nvidia.com/dynamo/dev/recipes/minimax-m3)
