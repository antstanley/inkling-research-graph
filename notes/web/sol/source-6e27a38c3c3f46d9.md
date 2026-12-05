---
type: document
title: "LLM Samplers Explained · GitHub"
resource: https://gist.github.com/kalomaze/4473f3f975ff5e5fade06e632498f73e
description: Findings from the retrieved public document.
source_sha256: 2f45bdfc2d7a8e5830ccca3a3a4edefb9308a7f991f6cb83ad2c57f3ae1eec07
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- Min P keeps candidate tokens whose probabilities meet a threshold set as a fraction of the most probable token's probability. [Primary source](https://gist.github.com/kalomaze/4473f3f975ff5e5fade06e632498f73e)
- Applying temperature before Min P can change which tokens pass the cutoff. Applying temperature after Min P changes only the probabilities of the retained tokens. [Primary source](https://gist.github.com/kalomaze/4473f3f975ff5e5fade06e632498f73e)
