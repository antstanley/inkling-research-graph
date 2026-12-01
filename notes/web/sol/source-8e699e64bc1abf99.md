---
type: document
title: "Tokenizer"
resource: https://docs.nvidia.com/dynamo/v1.1.1/components/frontend/tokenizer.md
description: Findings from the retrieved public document.
source_sha256: a3b6c464e2b5bd43c9b2411d12beb773042f2ed39a1de3659eb1d14185697351
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- Dynamo's fastokens backend uses fastokens for encoding and HuggingFace for decoding. [Primary source](https://docs.nvidia.com/dynamo/v1.1.1/components/frontend/tokenizer.md)
- If fastokens fails to load a tokenizer, Dynamo logs a warning and switches to the standard HuggingFace backend automatically. [Primary source](https://docs.nvidia.com/dynamo/v1.1.1/components/frontend/tokenizer.md)
