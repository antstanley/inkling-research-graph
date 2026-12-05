---
type: document
title: "Issue 724: DefaultConstructible is not defined"
resource: https://cplusplus.github.io/LWG/issue724
description: Findings from the retrieved public document.
source_sha256: 384e931bb8274e9edcd7a7c5cb0721b7d99d2c4aba95324607a20c30e2cbac8d
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- LWG issue 724 identifies a missing definition for DefaultConstructible, a requirement cited in several places in the August 2007 C++ working draft N2369. [Primary source](https://cplusplus.github.io/LWG/issue724)
- The proposed resolution specifies that T t; default-initializes the declared object, while T u{}; value-initializes it. [Primary source](https://cplusplus.github.io/LWG/issue724)
