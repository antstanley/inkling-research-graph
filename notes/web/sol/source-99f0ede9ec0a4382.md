---
type: document
title: "Fast Model Weight Loading"
resource: https://docs.nvidia.com/dynamo/dev/kubernetes/model-deployment/model-loading/fast-model-loading.md
description: Findings from the retrieved public document.
source_sha256: fd942167acf7689d7ecdb09e506c3052e281ed79ef5123d7421a89767ff6a879
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- The Runai Model Streamer uses multiple worker threads to issue large reads concurrently when loading model weights. [Primary source](https://docs.nvidia.com/dynamo/dev/kubernetes/model-deployment/model-loading/fast-model-loading.md)
- In a 554 GiB deployment on Azure Managed Lustre, NVIDIA reports that combining the streaming loader with wider file striping reduced weight load time from 4,575 to 318 seconds. [Primary source](https://docs.nvidia.com/dynamo/dev/kubernetes/model-deployment/model-loading/fast-model-loading.md)
