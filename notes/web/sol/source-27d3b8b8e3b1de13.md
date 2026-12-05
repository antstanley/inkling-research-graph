---
type: document
title: "flat_map — Ray 2.60.1"
resource: https://docs.ray.io/en/latest/data/api/doc/ray.data.Dataset.flat_map.html
description: Findings from the retrieved public document.
source_sha256: 381ad8838ae3a6bc05b1231f5081b979244f7c40a5ec9c461bd0d5ca3cb775f4
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- Ray Data's flat_map applies a transformation to each input row and flattens the results into a new dataset, allowing each input row to produce multiple output rows. [Primary source](https://docs.ray.io/en/latest/data/api/doc/ray.data.Dataset.flat_map.html)
- Ray Data runs flat_map functions in stateless Ray tasks and callable classes in stateful Ray actors. [Primary source](https://docs.ray.io/en/latest/data/api/doc/ray.data.Dataset.flat_map.html)
