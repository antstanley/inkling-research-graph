---
type: document
title: "Pool Relay Configuration"
resource: https://docs.nvidia.com/dynamo/dev/reference/components/pool-relay-configuration.md
description: Findings from the retrieved public document.
source_sha256: e37803a172b8abf9cf9f9330fe8d919a05f00f76ad677b10be977ac6df7796b9
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- The experimental Pool Relay collects worker KV-cache events from a discovery cluster and publishes cache locality, serving readiness, and load information for external consumers. [Primary source](https://docs.nvidia.com/dynamo/dev/reference/components/pool-relay-configuration.md)
- The Relay renews its routing pool registration at the interval set by Global Discovery. The service lists the pool while the registration is current. [Primary source](https://docs.nvidia.com/dynamo/dev/reference/components/pool-relay-configuration.md)

## Extracted text segment 2

- The source specifies that a complete snapshot chunk carries 4 MiB of bucket words plus framing, exceeding tonic’s default receive limit. [Primary source](https://docs.nvidia.com/dynamo/dev/reference/components/pool-relay-configuration.md)
- The WAN listener exposes gRPC reflection and the standard gRPC health service. [Primary source](https://docs.nvidia.com/dynamo/dev/reference/components/pool-relay-configuration.md)
