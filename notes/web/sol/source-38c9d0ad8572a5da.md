---
type: document
title: "cpp-httplib/README-stream.md at master · yhirose/cpp-httplib · GitHub"
resource: https://github.com/yhirose/cpp-httplib/blob/master/README-stream.md
description: Findings from the retrieved public document.
source_sha256: 0455ab07b9b4cdedd24f5390f87928122e1dde05a601f7170094962f56bbe337
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- The cpp-httplib streaming API reads response data directly from the network socket and exposes the body through a chunk-by-chunk iterator. [Primary source](https://github.com/yhirose/cpp-httplib/blob/master/README-stream.md)
- According to the documentation, the streaming APIs enforce the client's payload size limit on both the received body and the decompressed body. [Primary source](https://github.com/yhirose/cpp-httplib/blob/master/README-stream.md)
