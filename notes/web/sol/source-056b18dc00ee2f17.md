---
type: document
title: "llama.cpp/docs/multimodal/tts.md at master · ggml-org/llama.cpp · GitHub"
resource: https://github.com/ggml-org/llama.cpp/blob/master/docs/multimodal/tts.md
description: Findings from the retrieved public document.
source_sha256: 11bde0fea89256f12301e590725d1febdfc8b7283662e7c318f8d994546cc79d
reading_scope: Full extracted publisher body
reviewed_chunks: 3
---

## Extracted text segment 1

- llama.cpp uses libmtmd to generate audio. [Primary source](https://github.com/ggml-org/llama.cpp/blob/master/docs/multimodal/tts.md)
- According to the documentation, Fish Audio Drama 3 uses the Fish DAC to decode audio codes into 44.1 kHz audio. [Primary source](https://github.com/ggml-org/llama.cpp/blob/master/docs/multimodal/tts.md)
- llama.cpp supports both Chatterbox Turbo and Chatterbox Multilingual V3. The documentation lists 23 languages for the multilingual variant. [Primary source](https://github.com/ggml-org/llama.cpp/blob/master/docs/multimodal/tts.md)

## Extracted text segment 2

- YuE2-3B generates vocals and accompaniment from a style prompt and lyrics in 48 kHz stereo. [Primary source](https://github.com/ggml-org/llama.cpp/blob/master/docs/multimodal/tts.md)
- MiniMax Music 3 uses the backbone and RVQ depth decoder to produce eight codes per 40 ms frame, then passes their hidden states to a flow-matching transformer. [Primary source](https://github.com/ggml-org/llama.cpp/blob/master/docs/multimodal/tts.md)
- Hibiki translates spoken French into spoken English in real time. The source reports that it exchanges audio with llama-server every 80 ms. [Primary source](https://github.com/ggml-org/llama.cpp/blob/master/docs/multimodal/tts.md)

## Extracted text segment 3

- VoxCPM2 synthesizes speech in the language of the input text. [Primary source](https://github.com/ggml-org/llama.cpp/blob/master/docs/multimodal/tts.md)
- The source describes a causal AudioVAE that decodes continuous latents into 48 kHz audio. [Primary source](https://github.com/ggml-org/llama.cpp/blob/master/docs/multimodal/tts.md)
- The voice cloning feature uses a reference audio clip and works without a transcript. [Primary source](https://github.com/ggml-org/llama.cpp/blob/master/docs/multimodal/tts.md)
