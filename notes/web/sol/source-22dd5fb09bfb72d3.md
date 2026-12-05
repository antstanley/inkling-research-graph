---
type: document
title: "DeepSeek-R1 671B multi-host Deployment in AIBrix | AIBrix Blogs"
resource: https://aibrix.github.io/posts/2025-03-10-deepseek-r1/
description: Findings from the retrieved public document.
source_sha256: 3026c5ffdb14b8f763c0621863d9c9bd1fbad9a1a5b864fd43d542cc0da6473f
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- AIBrix treats each Ray cluster as one distributed inference replica. [Primary source](https://aibrix.github.io/posts/2025-03-10-deepseek-r1/)
- In a multi-node deployment, the AIBrix router sends inference requests only to the head node, which hosts the vLLM HTTP server. [Primary source](https://aibrix.github.io/posts/2025-03-10-deepseek-r1/)
