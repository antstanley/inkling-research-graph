---
type: document
title: "Request: NUMA support · Issue #660 · LostRuins/koboldcpp · GitHub"
resource: https://github.com/LostRuins/koboldcpp/issues/660
description: Findings from the retrieved public document.
source_sha256: 5750477d9fa334f55bf3a425f0376e8aed6053ed00faeaa7ff2a79597b9acc9a
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- A commenter reports testing NUMA-aware scheduling with numactl and KoboldCpp on a single-socket EPYC 7763. [Primary source](https://github.com/LostRuins/koboldcpp/issues/660)
- The proposed KoboldCpp change would expose NUMA support through a new command-line argument and initialize NUMA after the llama.cpp backend. [Primary source](https://github.com/LostRuins/koboldcpp/issues/660)
