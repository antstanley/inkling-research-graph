---
type: document
title: "Voice Pipelines"
resource: https://docs.nvidia.com/dynamo/dev/speech/voice-pipelines.md
description: Findings from the retrieved public document.
source_sha256: 9252d85dc1ae5a9a46d04e36ad2aa462b8cb5afb42a983f7e2154aa72a5a6153
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- Dynamo supports a voice pipeline with separate speech recognition, language model, and text-to-speech workers, as well as a single vLLM-Omni model that accepts and returns audio. [Primary source](https://docs.nvidia.com/dynamo/dev/speech/voice-pipelines.md)
- Incremental text input lets the language model prefill complete KV cache blocks from partial transcripts while the user is still speaking. [Primary source](https://docs.nvidia.com/dynamo/dev/speech/voice-pipelines.md)
