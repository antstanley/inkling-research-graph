---
type: document
title: "Model failover - OpenClaw"
resource: https://docs.openclaw.ai/concepts/model-failover
description: Findings from the retrieved public document.
source_sha256: fbc169cfafce06f6df901cde8a02e9710ed66d91c15ab34254050947a99406a4
reading_scope: Full extracted publisher body
reviewed_chunks: 5
---

## Extracted text segment 1

- OpenClaw can rotate authentication profiles within the current provider before trying the next configured model. [Primary source](https://docs.openclaw.ai/concepts/model-failover)
- OpenClaw includes usage from completed model attempts even when their answers are discarded during fallback. [Primary source](https://docs.openclaw.ai/concepts/model-failover)

## Extracted text segment 2

- OpenClaw uses the configured fallback chain when a user selects the agent's configured primary model. [Primary source](https://docs.openclaw.ai/concepts/model-failover)
- OpenClaw pins automatically chosen authentication profiles per session to help keep provider caches warm. [Primary source](https://docs.openclaw.ai/concepts/model-failover)

## Extracted text segment 3

- After a rate-limit fallback succeeds, OpenClaw tries that model first on subsequent turns in the same session. [Primary source](https://docs.openclaw.ai/concepts/model-failover)
- OpenClaw gives each fallback model its own full timeout budget, so the total elapsed time can exceed the per-attempt setting. [Primary source](https://docs.openclaw.ai/concepts/model-failover)

## Extracted text segment 4

- An explicit empty fallback list keeps OpenClaw on the requested model and prevents it from retrying with the configured primary. [Primary source](https://docs.openclaw.ai/concepts/model-failover)
- OpenClaw records the answering model and the overflow reason when a fallback succeeds after a context overflow. [Primary source](https://docs.openclaw.ai/concepts/model-failover)

## Extracted text segment 5

- The Control UI shows a single failure notice when a run exhausts its recovery attempts. [Primary source](https://docs.openclaw.ai/concepts/model-failover)
- The recovery allowance for each admitted retry or fallback request begins when that request starts. [Primary source](https://docs.openclaw.ai/concepts/model-failover)
