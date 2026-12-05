---
type: document
title: "cplusplus.com"
resource: https://cplusplus.com/reference/cfenv/feupdateenv/
description: Findings from the retrieved public document.
source_sha256: 9eb1987b8ac77ed90b752e6fb614c0c12411bb941f353e8330607679f7b768cb
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- The feupdateenv function attempts to install the specified floating-point environment and then re-raise the exceptions that were set before the call. [Primary source](https://cplusplus.com/reference/cfenv/feupdateenv/)
- In C11 and C++11 implementations, each thread has its own floating-point environment, and a new thread starts with a copy of the spawning thread’s current state. [Primary source](https://cplusplus.com/reference/cfenv/feupdateenv/)
