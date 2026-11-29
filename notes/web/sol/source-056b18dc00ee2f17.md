---
type: document
title: "llama.cpp/docs/multimodal/tts.md at master · ggml-org/llama.cpp · GitHub"
resource: https://github.com/ggml-org/llama.cpp/blob/master/docs/multimodal/tts.md
description: Findings from the retrieved public document.
source_sha256: 11bde0fea89256f12301e590725d1febdfc8b7283662e7c318f8d994546cc79d
reading_scope: Selected publisher passages
---

- llama.cpp uses libmtmd to generate audio through the llama-tts command-line tool and llama-server APIs. [Primary source](https://github.com/ggml-org/llama.cpp/blob/master/docs/multimodal/tts.md)
- For YuE2, the source reports that reducing flow matching from 32 to 16 steps makes the NAR and VAE stages together about 35% faster, with about 0.2 dB of spectral difference from the reference. [Primary source](https://github.com/ggml-org/llama.cpp/blob/master/docs/multimodal/tts.md)
- Hibiki translates spoken French into spoken English in real time and runs exclusively through llama-server’s realtime endpoint. [Primary source](https://github.com/ggml-org/llama.cpp/blob/master/docs/multimodal/tts.md)
