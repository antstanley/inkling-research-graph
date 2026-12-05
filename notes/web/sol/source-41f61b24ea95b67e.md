---
type: document
title: "Execution control library (since C++26) - cppreference.com"
resource: https://en.cppreference.com/cpp/execution
description: Findings from the retrieved public document.
source_sha256: ea4ed50754e3bc927725980c699b8e9b7092188299f67de73fac8ac7567f0da9
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- The C++26 Execution Control library provides a framework for managing asynchronous work across generic execution resources and composing that work into task graphs. [Primary source](https://en.cppreference.com/cpp/execution)
- Receivers consume asynchronous results from senders through three completion channels: value for success, error for failure, and stopped for cancellation. [Primary source](https://en.cppreference.com/cpp/execution)

## Extracted text segment 2

- C++26 sender algorithms express asynchronous computations by composing senders into chains or graphs. [Primary source](https://en.cppreference.com/cpp/execution)
- The C++26 when_all adaptor produces a sender that completes after every input sender has finished. [Primary source](https://en.cppreference.com/cpp/execution)
