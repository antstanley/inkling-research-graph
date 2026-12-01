---
type: document
title: "An Organizational Second Brain: Building an AI That Learns From Experts - Engineering at Meta"
resource: https://engineering.fb.com/2026/09/02/ml-applications/organizational-second-brain-ai-learns-from-experts/
description: Findings from the retrieved public document.
source_sha256: 085e12ee325eba9e03b230a1ec4c6b689205610862a316bbce09bf1cc1fed2f7
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- The authors report that restructuring the agent into stages that load only relevant instructions and knowledge reduced token use per turn by about 80 percent. [Primary source](https://engineering.fb.com/2026/09/02/ml-applications/organizational-second-brain-ai-learns-from-experts/)
- The agent’s improvement loop turns expert corrections into targeted edits, checks them for regressions, and submits them for expert review. [Primary source](https://engineering.fb.com/2026/09/02/ml-applications/organizational-second-brain-ai-learns-from-experts/)

## Extracted text segment 2

- The pipeline classifies an error as a recipe problem when the correct answer was in the agent’s source materials, a knowledge gap when it was absent, and an ambiguity when experts disagree. [Primary source](https://engineering.fb.com/2026/09/02/ml-applications/organizational-second-brain-ai-learns-from-experts/)
- After an approved fix lands, the pipeline automatically adds the original failing scenario and its validated answer to the regression suite. [Primary source](https://engineering.fb.com/2026/09/02/ml-applications/organizational-second-brain-ai-learns-from-experts/)
