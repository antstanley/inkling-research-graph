---
type: document
title: Shadow IKV serving design
resource: https://github.com/Eriskii/inkling-ikv/blob/ab18bc6d7a9e3e7bb5f237dd9853fc71407801ae/DESIGN.md
description: Proposed workflow for compiling workspace documents and attaching cache state to live sessions.
---

The design proposes a watcher that queues changed workspace files, a content-addressed store that holds compiled cartridges, and serving integrations that attach one when an eligible file is read. It discusses placement of tool framing and line-number tokens, compatibility with per-agent state and adapters, and fallbacks when approximate reuse degrades output quality. The roadmap includes proposal stages beyond the companion README's documented workflow. [Pinned design](https://github.com/Eriskii/inkling-ikv/blob/ab18bc6d7a9e3e7bb5f237dd9853fc71407801ae/DESIGN.md)

Design references include the main engine's cache-sharing probes and earlier work on cross-context reuse and shared storage. [Engine](erisinky.md) [KVComm](../papers/kvcomm.md) [TokenDance](../papers/tokendance.md)
