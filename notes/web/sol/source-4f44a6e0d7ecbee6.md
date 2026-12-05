---
type: document
title: "C++ named requirements: UnformattedOutputFunction - cppreference.com"
resource: https://en.cppreference.com/cpp/named_req/UnformattedOutputFunction
description: Findings from the retrieved public document.
source_sha256: fecf525d1753caf975ea531a581952d9124cdb189ea640bd42a8288d687a9fe3
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- A C++ unformatted output function constructs a basic_ostream::sentry with automatic storage duration before checking whether output can proceed. [Primary source](https://en.cppreference.com/cpp/named_req/UnformattedOutputFunction)
- If output throws an exception, the function sets badbit on the stream and rethrows the exception if the stream's exception mask includes badbit. [Primary source](https://en.cppreference.com/cpp/named_req/UnformattedOutputFunction)
