---
type: document
title: "Profiler Guide"
resource: https://docs.nvidia.com/dynamo/v1.1.1/components/profiler/profiler-guide.md
description: Findings from the retrieved public document.
source_sha256: 6d7f6cc61bd6ba1e39113e096342a0bb5a69261b03590ebb05abfbf65bf257f8
reading_scope: Full extracted publisher body
reviewed_chunks: 3
---

## Extracted text segment 1

- Dynamo Profiler uses the model, hardware, and SLA targets to select prefill and decode engine configurations and produce deployable YAML. [Primary source](https://docs.nvidia.com/dynamo/v1.1.1/components/profiler/profiler-guide.md)
- Thorough profiling deploys each candidate configuration as a Kubernetes workload and benchmarks it with AIPerf. [Primary source](https://docs.nvidia.com/dynamo/v1.1.1/components/profiler/profiler-guide.md)

## Extracted text segment 2

- AIPerf profiles models by measuring inference performance on test deployments in Kubernetes. [Primary source](https://docs.nvidia.com/dynamo/v1.1.1/components/profiler/profiler-guide.md)
- AI Configurator uses simulation to estimate which inference configurations will perform best. [Primary source](https://docs.nvidia.com/dynamo/v1.1.1/components/profiler/profiler-guide.md)

## Extracted text segment 3

- The profiler logs a warning and adjusts the SLA to the best value it can achieve. [Primary source](https://docs.nvidia.com/dynamo/v1.1.1/components/profiler/profiler-guide.md)
- The guide estimates that the rapid search strategy takes about 30 seconds to profile. [Primary source](https://docs.nvidia.com/dynamo/v1.1.1/components/profiler/profiler-guide.md)
