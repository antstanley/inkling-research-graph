---
type: document
title: "parttypes.cc - platform/external/gptfdisk - Git at Google"
resource: https://android.googlesource.com/platform/external/gptfdisk/+/refs/heads/main/parttypes.cc
description: Findings from the retrieved public document.
source_sha256: 90c4ccac1fa72b783e5c2c12de19c27d48cb7b9d2e9fe68d015935d08a953d29
reading_scope: Full extracted publisher body
reviewed_chunks: 3
---

## Extracted text segment 1

- GPT fdisk derives its base partition type codes by multiplying the corresponding MBR type codes by 0x0100. [Primary source](https://android.googlesource.com/platform/external/gptfdisk/+/refs/heads/main/parttypes.cc)
- GPT fdisk initializes its shared partition type list when the first PartType instance is constructed. [Primary source](https://android.googlesource.com/platform/external/gptfdisk/+/refs/heads/main/parttypes.cc)

## Extracted text segment 2

- The source describes converting FreeBSD partitions in place and leaving disklabel handling to FreeBSD. [Primary source](https://android.googlesource.com/platform/external/gptfdisk/+/refs/heads/main/parttypes.cc)
- The partition catalog includes a Fuchsia type for persistent, writable, encrypted system data. [Primary source](https://android.googlesource.com/platform/external/gptfdisk/+/refs/heads/main/parttypes.cc)

## Extracted text segment 3

- GPT fdisk stores partition type records in a linked list and appends new records to its tail. [Primary source](https://android.googlesource.com/platform/external/gptfdisk/+/refs/heads/main/parttypes.cc)
- The partition type listing matches a search substring against type descriptions without regard to letter case. [Primary source](https://android.googlesource.com/platform/external/gptfdisk/+/refs/heads/main/parttypes.cc)
