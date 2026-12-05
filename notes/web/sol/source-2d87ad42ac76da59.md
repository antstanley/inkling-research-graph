---
type: document
title: "audiofile: heap-based buffer overflow in alaw2linear_buf (G711.cpp) | agostino's blog"
resource: https://blogs.gentoo.org/ago/2017/02/20/audiofile-heap-based-buffer-overflow-in-alaw2linear_buf-g711-cpp/
description: Findings from the retrieved public document.
source_sha256: 391d59904a21ca5a1fdcde239ca68cfc6d3b6dc309ca2b39a7d159c7e0aeb5e3
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- Audiofile is a C library that reads and writes audio files in several common formats. [Primary source](https://blogs.gentoo.org/ago/2017/02/20/audiofile-heap-based-buffer-overflow-in-alaw2linear_buf-g711-cpp/)
- The report's AddressSanitizer trace shows a two-byte write immediately past the end of a heap allocation in audiofile's alaw2linear_buf function. [Primary source](https://blogs.gentoo.org/ago/2017/02/20/audiofile-heap-based-buffer-overflow-in-alaw2linear_buf-g711-cpp/)
