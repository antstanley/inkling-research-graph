---
type: document
title: "Windows: an argument ending in a backslash breaks the command line · Issue #100 · sheredom/subprocess.h · GitHub"
resource: https://github.com/sheredom/subprocess.h/issues/100
description: Findings from the retrieved public document.
source_sha256: 3e167efe70a4978f1e074498c6da05fe308be2bfee28cbf1645744cedfec6aa7
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- The report describes a Windows argument handling bug when llama.cpp uses subprocess.h to launch MCP servers. [Primary source](https://github.com/sheredom/subprocess.h/issues/100)
- The report attributes the merging of subsequent arguments to a trailing backslash that escapes the closing quote of an argument containing a space. [Primary source](https://github.com/sheredom/subprocess.h/issues/100)
