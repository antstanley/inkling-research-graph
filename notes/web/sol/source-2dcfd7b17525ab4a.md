---
type: document
title: "GitHub - VasuBhakt/DrutaDB: DrutaDB is an event-driven, single-threaded, in-memory key-value data store and real-time pubsub engine written in C++23. · GitHub"
resource: https://github.com/VasuBhakt/DrutaDB
description: Findings from the retrieved public document.
source_sha256: 2afedf3a55c92b38165015a2d299073e231d043e7835d2b749314aa8d2b35380
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- DrutaDB restores its in-memory state at startup by replaying its append-only log through its internal RESP parser. [Primary source](https://github.com/VasuBhakt/DrutaDB)
- DrutaDB's publish-subscribe engine encodes each published message in RESP once and reuses the resulting buffer for every subscriber. [Primary source](https://github.com/VasuBhakt/DrutaDB)
