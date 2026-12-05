---
type: document
title: "'localhost' connection issue · Issue #366 · yhirose/cpp-httplib · GitHub"
resource: https://github.com/yhirose/cpp-httplib/issues/366
description: Findings from the retrieved public document.
source_sha256: 152b581f78bc3f3821b4f92fd8d886f06caae2c08593c939644b191874107cc2
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- The reporter traced the roughly two-second delay per request to a failed IPv6 localhost connection attempt before fallback to IPv4. [Primary source](https://github.com/yhirose/cpp-httplib/issues/366)
- A separate Windows x64 release benchmark reported 71 milliseconds of elapsed time for five GET requests and one POST request. [Primary source](https://github.com/yhirose/cpp-httplib/issues/366)
