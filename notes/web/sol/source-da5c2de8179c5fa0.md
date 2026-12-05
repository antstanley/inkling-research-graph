---
type: document
title: "dynamo/docs/fern/pages/developer-guide/knowledge-base/modular-components/planner/planner-guide.md at main · ai-dynamo/dynamo · GitHub"
resource: https://github.com/ai-dynamo/dynamo/blob/main/docs/fern/pages/developer-guide/knowledge-base/modular-components/planner/planner-guide.md
description: Findings from the retrieved public document.
source_sha256: 46e6e22ad440169ea0ffb14921a7f46ad2254c2e0c970a9747f1ab447c80c797
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- Dynamo Planner adjusts prefill and decode replica counts at runtime to meet latency targets. [Primary source](https://github.com/ai-dynamo/dynamo/blob/main/docs/fern/pages/developer-guide/knowledge-base/modular-components/planner/planner-guide.md)
- In advisory mode, Dynamo Planner calculates and reports recommended replica counts while leaving the deployment unchanged. [Primary source](https://github.com/ai-dynamo/dynamo/blob/main/docs/fern/pages/developer-guide/knowledge-base/modular-components/planner/planner-guide.md)

## Extracted text segment 2

- The Planner’s runtime API applies endpoint and GPU budget updates on the next planning tick and keeps them in process memory. [Primary source](https://github.com/ai-dynamo/dynamo/blob/main/docs/fern/pages/developer-guide/knowledge-base/modular-components/planner/planner-guide.md)
- Periodic retune evaluates candidate settings by replaying the latest completed request window once per candidate, starting from the replica counts observed at the beginning of that window. [Primary source](https://github.com/ai-dynamo/dynamo/blob/main/docs/fern/pages/developer-guide/knowledge-base/modular-components/planner/planner-guide.md)
