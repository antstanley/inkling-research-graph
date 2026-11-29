---
type: document
title: inkling-ikv
resource: https://github.com/Eriskii/inkling-ikv/tree/ab18bc6d7a9e3e7bb5f237dd9853fc71407801ae
description: Companion cartridge format and local document harness for erisinky.
---

The companion harness precomputes cache state from workspace documents and attaches that state when the documents are needed. It supports dense or sparse live cache modes and can reuse eligible file slices. Its README describes a document mode limited to listing and reading files, alongside a general coding mode with a macOS Seatbelt sandbox. [Pinned README](https://github.com/Eriskii/inkling-ikv/blob/ab18bc6d7a9e3e7bb5f237dd9853fc71407801ae/README.md)

Persistent cartridges and disk-tiered cache pages are derived from document contents. A defensive deployment should apply the source document's access and retention rules to its derived cache, check authorization when a cache hit serves content, and keep private state scoped to its authorized workspace or principal. Content identity supports invalidation and deduplication. Authorization still depends on the requester and the source policy.

- [Inference engine](erisinky.md)
- [Author's sparse paging and cartridge experiments](../article/inkling-ikv.md)
- [Shadow IKV serving design](harness-design.md)
- [Companion research notes and named prior art](research-notes.md)
- [Companion benchmark matrix](benchmark-matrix.md)
