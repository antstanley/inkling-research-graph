---
type: document
title: "External Trainer Integration"
resource: https://docs.nvidia.com/dynamo/dev/reinforcement-learning/external-trainer-integration.md
description: Findings from the retrieved public document.
source_sha256: 05932b4b7c563d30a58d1d1526952974c6a29ae39b0ea982c2ecaf4b8b3a9847
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- External trainers route rollout generation through the shared Dynamo frontend and send state-changing operations directly to trusted workers. [Primary source](https://docs.nvidia.com/dynamo/dev/reinforcement-learning/external-trainer-integration.md)
- The trainer or rollout orchestrator manages synchronization barriers, retries, sample acceptance, policy freshness, and recovery from partial updates. [Primary source](https://docs.nvidia.com/dynamo/dev/reinforcement-learning/external-trainer-integration.md)
