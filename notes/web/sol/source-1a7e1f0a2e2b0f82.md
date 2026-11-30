---
type: document
title: "Deduplication — BTRFS documentation"
resource: https://btrfs.readthedocs.io/en/latest/Deduplication.html
description: Findings from the retrieved public document.
source_sha256: 4a97216166930c38a8135d6953e11bb7e2ad874f27c70da9339541a6f016c89f
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- BTRFS supports out-of-band deduplication and lets userspace tools choose which data to examine. [Primary source](https://btrfs.readthedocs.io/en/latest/Deduplication.html)
- The filesystem compares blocks byte for byte before making the two files share the same data range. [Primary source](https://btrfs.readthedocs.io/en/latest/Deduplication.html)
