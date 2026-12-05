---
type: document
title: "GitHub - simdjson/simdjson: Parsing gigabytes of JSON per second : used by Facebook/Meta Velox, the Node.js runtime, ClickHouse, WatermelonDB, Apache Doris, Milvus, StarRocks · Git"
resource: https://github.com/simdjson/simdjson
description: Findings from the retrieved public document.
source_sha256: a102148e57ba969883e9b0e8e0a18f311461a48b6ee817ece0d807721c5818cb
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- simdjson selects a parser implementation at runtime based on the host CPU. [Primary source](https://github.com/simdjson/simdjson)
- The project reports that its multithreaded parser can process newline-delimited JSON at more than 3 GB/s. [Primary source](https://github.com/simdjson/simdjson)
