---
type: document
title: "GLM-5.3 / GLM-5.3-Flash"
resource: https://docs.skyrl.ai/docs/models/glm
description: Findings from the retrieved public document.
source_sha256: 9024ae688e77a7c61b705118e251b728c314129d129f8149c722f0400b6c5668
reading_scope: Extracted publisher prose
---

- The Megatron backend supports full fine-tuning and LoRA for GLM-5.3 and GLM-5.3-Flash. The DAPO scripts use a 2k prompt budget and an 8k response budget. [Primary source](https://docs.skyrl.ai/docs/models/glm)
- The source reports that GLM-5.3 full fine-tuning with MXFP8 and rollout routing replay on 8×8 B200 GPUs raised AIME-2024 accuracy from 55.8% to 84.4% in 20 steps. [Primary source](https://docs.skyrl.ai/docs/models/glm)
- The source reports that GLM-5.3-Flash full fine-tuning with rollout routing replay on 8×8 B200 GPUs raised the held-out AIME-2024 average score from 0.072 to 0.711 in 30 steps. [Primary source](https://docs.skyrl.ai/docs/models/glm)
