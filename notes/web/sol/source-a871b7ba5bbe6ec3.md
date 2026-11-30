---
type: document
title: "Decision Models with SGLang"
resource: https://docs.nvidia.com/dynamo/dev/decision-model/sglang.md
description: Findings from the retrieved public document.
source_sha256: da0d649f27dd6777477c9c384fd2049c67e3416d17b11f3397c6388480353971
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- NVIDIA Dynamo’s experimental SGLang worker shares one candidate scorer across the OpenAI Decisions and Jev System One endpoints. [Primary source](https://docs.nvidia.com/dynamo/dev/decision-model/sglang.md)
- The guide reports that both endpoints return zero output tokens because the SGLang worker scores candidates using log probabilities without generating a token. [Primary source](https://docs.nvidia.com/dynamo/dev/decision-model/sglang.md)
