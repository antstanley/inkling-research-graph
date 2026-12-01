---
type: document
title: "std::abort - cppreference.com"
resource: https://en.cppreference.com/cpp/utility/program/abort
description: Findings from the retrieved public document.
source_sha256: a486fc7c12d43329c3294b1af25a07e92e1eecc1268116dbb248b414362a339d
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- std::abort causes abnormal program termination unless a SIGABRT handler installed through std::signal catches the signal and never returns. [Primary source](https://en.cppreference.com/cpp/utility/program/abort)
- The C++ implementation determines whether std::abort closes open resources such as files. [Primary source](https://en.cppreference.com/cpp/utility/program/abort)
