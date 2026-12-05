---
type: document
title: "cdn.kernel.org"
resource: https://cdn.kernel.org/pub/linux/kernel/v7.x/ChangeLog-7.2.15
description: Findings from the retrieved public document.
source_sha256: 89302dbf92084056a0bcbe726548654611d6bea5017f4b91480d1353792f00a1
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- The Linux kernel build update compares kallsyms symbol offsets as well as object file sizes to determine whether a third linking pass is needed. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v7.x/ChangeLog-7.2.15)
- The Turris Omnia MCU patch adds the missing device table export. The commit reports that an alias lookup resolved to the driver after the change. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v7.x/ChangeLog-7.2.15)

## Extracted text segment 2

- SMB Direct moves failed listener sockets to an orphaned list and queues cleanup to release them and free backlog capacity. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v7.x/ChangeLog-7.2.15)
- ksmbd waits for queued work on new connections or connections that need negotiation before reading another PDU, keeping the SMB operation table stable during negotiation. [Primary source](https://cdn.kernel.org/pub/linux/kernel/v7.x/ChangeLog-7.2.15)
