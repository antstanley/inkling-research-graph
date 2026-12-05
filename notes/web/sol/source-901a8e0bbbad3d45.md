---
type: document
title: "map_batches — Ray 2.60.1"
resource: https://docs.ray.io/en/latest/data/api/doc/ray.data.Dataset.map_batches.html
description: Findings from the retrieved public document.
source_sha256: 45771967248c8abfba81ba73f9a3883a76c17dd8b6686f45a87b85af0e3d130b
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- Ray Data uses stateful Ray actors to run callable classes in map_batches. [Primary source](https://docs.ray.io/en/latest/data/api/doc/ray.data.Dataset.map_batches.html)
- With zero_copy_batch enabled, Ray Data passes a read-only view of object-store data when batch format conversion requires no copy. [Primary source](https://docs.ray.io/en/latest/data/api/doc/ray.data.Dataset.map_batches.html)
