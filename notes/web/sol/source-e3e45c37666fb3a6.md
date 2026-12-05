---
type: document
title: "Global Discovery Service Configuration"
resource: https://docs.nvidia.com/dynamo/dev/reference/components/global-discovery-service-configuration.md
description: Findings from the retrieved public document.
source_sha256: 7c210e47c97e2548104c019eef85db5bbc083c9a76582d048ecc303397891b4d
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- NVIDIA Dynamo’s experimental Global Discovery Service publishes pool and router directories over HTTP for Global Routers and Pool Relays. [Primary source](https://docs.nvidia.com/dynamo/dev/reference/components/global-discovery-service-configuration.md)
- In Karmada and MCS modes, the service lists a pool while it has both an imported Ready Pool Relay endpoint and an active registration lease. [Primary source](https://docs.nvidia.com/dynamo/dev/reference/components/global-discovery-service-configuration.md)

## Extracted text segment 2

- Pool registrations carry a DynamoDB garbage collection timestamp set seven days after their last renewal. [Primary source](https://docs.nvidia.com/dynamo/dev/reference/components/global-discovery-service-configuration.md)
- During a DynamoDB failure, the pool listing uses the last successful read and removes pools as their leases expire. [Primary source](https://docs.nvidia.com/dynamo/dev/reference/components/global-discovery-service-configuration.md)
