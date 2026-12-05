---
type: document
title: "C++ named requirements: SeedSequence (since C++11) - cppreference.com"
resource: https://en.cppreference.com/cpp/named_req/SeedSequence
description: Findings from the retrieved public document.
source_sha256: c8524313228f78bc32b386cec34da4b12de3a6bc221dcc0328e4414180c9ebab
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- A C++ SeedSequence uses a range of integer inputs to produce unsigned values from 0 through 2³² − 1. [Primary source](https://en.cppreference.com/cpp/named_req/SeedSequence)
- Passing the 32-bit values emitted by param to a SeedSequence constructor reproduces the original object's current state. [Primary source](https://en.cppreference.com/cpp/named_req/SeedSequence)
