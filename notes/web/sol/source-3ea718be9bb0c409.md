---
type: document
title: "PD Disaggregation - SGLang Documentation"
resource: https://docs.sglang.io/docs/advanced_features/pd_disaggregation
description: Findings from the retrieved public document.
source_sha256: 25404aefa4c63663701c81550ba960862a1ae71ff016cf814452fcddee3b7342
reading_scope: Full extracted publisher body
reviewed_chunks: 3
---

## Extracted text segment 1

- SGLang’s PD disaggregation runs prefill and decode in separate serving processes. [Primary source](https://docs.sglang.io/docs/advanced_features/pd_disaggregation)
- Under the deferred KV allocation policy, decode waits for prefill to signal readiness before reserving destination slots. [Primary source](https://docs.sglang.io/docs/advanced_features/pd_disaggregation)

## Extracted text segment 2

- The source reports that GPU staging delivers 2–5× the throughput of per-token slice transfers at high concurrency. [Primary source](https://docs.sglang.io/docs/advanced_features/pd_disaggregation)
- NIXL uses UCX by default for KV cache transfers. [Primary source](https://docs.sglang.io/docs/advanced_features/pd_disaggregation)

## Extracted text segment 3

- The DeepSeek R1 setup runs prefill and decode in separate SGLang workers. [Primary source](https://docs.sglang.io/docs/advanced_features/pd_disaggregation)
- The decode worker is configured for up to 448 running requests. [Primary source](https://docs.sglang.io/docs/advanced_features/pd_disaggregation)
