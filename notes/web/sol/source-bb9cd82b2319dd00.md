---
type: document
title: "GitHub - ServeurpersoCom/yue2.cpp: Portable C++17 implementation of YuE2 AI Music Generator using GGML. Text + lyrics in, stereo 48kHz MP3 or WAV out. Runs on CPU, CUDA, ROCm, Meta"
resource: https://github.com/ServeurpersoCom/yue2.cpp
description: Findings from the retrieved public document.
source_sha256: 70cfabbdcac7a25a562d53ebe4a2187a7cfc61890d31bbadf7e177fa6a16ba85
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- The local YuE2 server uses GGML to turn style tags and lyrics into 48 kHz stereo songs and exposes the generated score in its browser interface. [Primary source](https://github.com/ServeurpersoCom/yue2.cpp)
- The non-autoregressive stage uses the autoregressive stage’s cached context and refines all audio frames jointly with midpoint flow matching. [Primary source](https://github.com/ServeurpersoCom/yue2.cpp)
