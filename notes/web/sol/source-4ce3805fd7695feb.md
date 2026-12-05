---
type: document
title: "141028 – Crash in JSC::DFG::StackLayoutPhase::run"
resource: https://bugs.webkit.org/show_bug.cgi?id=141028
description: Findings from the retrieved public document.
source_sha256: 6de19423f0b02cb2f4f1aa76ed8337e77183bf27efa728229749b4327e09587c
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- The WebKit report records a JavaScriptCore crash during DFG stack layout and says the reporter found it with afl-fuzz. [Primary source](https://bugs.webkit.org/show_bug.cgi?id=141028)
- A WebKit maintainer said that after the compiler changes, using the arguments identifier affected how arguments were accessed, and compiler tiers stopped treating it specially after bytecode generation. [Primary source](https://bugs.webkit.org/show_bug.cgi?id=141028)
