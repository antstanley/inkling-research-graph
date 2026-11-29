---
type: document
title: "Prefill-Decode Disaggregation (PD) — AIBrix"
resource: https://aibrix.readthedocs.io/latest/features/gateway-routing/pd-disaggregation.html
description: Findings from the retrieved public document.
source_sha256: 0b24d7ecd76469fcb30767ff263536af01ebd31c204ac8c670d91feb3dc1b9c2
reading_scope: Full extracted publisher body
reviewed_chunks: 4
---

## Extracted text segment 1

- AIBrix runs prefill and decode on dedicated pods so operators can scale the two phases independently. [Primary source](https://aibrix.readthedocs.io/latest/features/gateway-routing/pd-disaggregation.html)
- The AIBrix gateway ranks candidate pods using signals that include current load, queue depth, and pod availability. [Primary source](https://aibrix.readthedocs.io/latest/features/gateway-routing/pd-disaggregation.html)

## Extracted text segment 2

- AIBrix standard inference pods handle both prefill and decode on one GPU and can absorb overflow when disaggregated pairs are at capacity. [Primary source](https://aibrix.readthedocs.io/latest/features/gateway-routing/pd-disaggregation.html)
- The token_load prefill policy estimates load using prompt token counts, so longer prompts contribute more load than shorter ones. [Primary source](https://aibrix.readthedocs.io/latest/features/gateway-routing/pd-disaggregation.html)

## Extracted text segment 3

- The gateway records each prefill charge in the same critical section that selects the pod, so concurrent selections account for each other’s charges. [Primary source](https://aibrix.readthedocs.io/latest/features/gateway-routing/pd-disaggregation.html)
- Hybrid cache-load scoring ranks idle pods by cached prefix match and discounts busy pods’ load based on the match. [Primary source](https://aibrix.readthedocs.io/latest/features/gateway-routing/pd-disaggregation.html)

## Extracted text segment 4

- When prompt-length bucketing is enabled, a roleset qualifies only if both its prefill and decode pods declare ranges that cover the request’s prompt length. [Primary source](https://aibrix.readthedocs.io/latest/features/gateway-routing/pd-disaggregation.html)
- The gateway selects the roleset with the lowest sum of normalized prefill and decode scores and uses both candidate pods from that roleset. [Primary source](https://aibrix.readthedocs.io/latest/features/gateway-routing/pd-disaggregation.html)
