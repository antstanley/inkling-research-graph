---
type: document
title: "Compression - btrfs Wiki"
resource: https://archive.kernel.org/oldwiki/btrfs.wiki.kernel.org/index.php/Compression.html
description: Findings from the retrieved public document.
source_sha256: c2cd1362591435608266c6d7e3950f0419b99fe6c34a2ae72392385814ea4064
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- The archived Btrfs wiki lists ZLIB, LZO, and ZSTD as supported algorithms for transparent file compression. [Primary source](https://archive.kernel.org/oldwiki/btrfs.wiki.kernel.org/index.php/Compression.html)
- Btrfs records the compression algorithm for each extent, allowing a single file to contain extents compressed with different algorithms. [Primary source](https://archive.kernel.org/oldwiki/btrfs.wiki.kernel.org/index.php/Compression.html)
