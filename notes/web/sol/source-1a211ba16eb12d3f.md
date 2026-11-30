---
type: document
title: "Understanding KVBM components"
resource: https://docs.nvidia.com/dynamo/v-0-8-0/components/kvbm/components.md
description: Findings from the retrieved public document.
source_sha256: 8e1e3181a9f265665bd2f47d1b626ee4a0650e195913fdc7ac8218a5d48eba82
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- KVBM draws on the KV block managers in vLLM and SGLang and on memory tiering practices from GPU programming. [Primary source](https://docs.nvidia.com/dynamo/v-0-8-0/components/kvbm/components.md)
- During disk-to-device onboarding, KVBM loads a disk block directly into GPU memory. [Primary source](https://docs.nvidia.com/dynamo/v-0-8-0/components/kvbm/components.md)
