---
type: document
title: "Technical Note TN2166: Secrets of the GPT"
resource: https://developer.apple.com/library/archive/technotes/tn2166/_index.html
description: Findings from the retrieved public document.
source_sha256: 1cb2f79852aee55e8dc833fbb214a7840feb90b239cad46e949f59b2ce594927
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- The technote introduces GPT and describes how Apple implements it. [Primary source](https://developer.apple.com/library/archive/technotes/tn2166/_index.html)
- The protective MBR presents a single unknown partition to software that does not recognize GPT, helping prevent accidental disk modifications. [Primary source](https://developer.apple.com/library/archive/technotes/tn2166/_index.html)

## Extracted text segment 2

- GPT requires the disk’s final block to hold the backup partition table header. [Primary source](https://developer.apple.com/library/archive/technotes/tn2166/_index.html)
- The protective MBR helps prevent software that does not recognize GPT from accidentally modifying the disk. [Primary source](https://developer.apple.com/library/archive/technotes/tn2166/_index.html)
