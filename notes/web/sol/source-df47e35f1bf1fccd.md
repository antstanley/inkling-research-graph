---
type: document
title: "1.30. Barebox State Framework — barebox 2026.11.0 documentation"
resource: https://barebox.org/doc/latest/user/state.html?highlight=guid
description: Findings from the retrieved public document.
source_sha256: 1177431c7de0f158b37aded8514cb5b8a9145c8f12564aec899940cd8e1760d3
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- The barebox state framework uses persistent memory to share a set of variables between barebox and Linux userspace. [Primary source](https://barebox.org/doc/latest/user/state.html?highlight=guid)
- The circular storage backend appends updates within a flash eraseblock and erases it when full to reduce erase cycles. [Primary source](https://barebox.org/doc/latest/user/state.html?highlight=guid)

## Extracted text segment 2

- Barebox packs redundant state copies back to back within each NOR flash eraseblock and pads each copy to the write granularity reported by the MTD device. [Primary source](https://barebox.org/doc/latest/user/state.html?highlight=guid)
- The MTD layer detects and marks bad NAND eraseblocks, then excludes them from future use. [Primary source](https://barebox.org/doc/latest/user/state.html?highlight=guid)
