---
type: document
title: "Metrics Catalog"
resource: https://docs.nvidia.com/dynamo/dev/reference/observability/metrics-catalog.md
description: Findings from the retrieved public document.
source_sha256: e2b4e0e3a572ca47e79e8ed104959ccfb122cc066f75428c1d2db4da23899f72
reading_scope: Full extracted publisher body
reviewed_chunks: 10
---

## Extracted text segment 1

- Dynamo serves metrics in Prometheus exposition format through its HTTP metrics endpoint. [Primary source](https://docs.nvidia.com/dynamo/dev/reference/observability/metrics-catalog.md)
- For request-populated metrics, Dynamo exposes a time series for a label combination only after the first request that matches it. [Primary source](https://docs.nvidia.com/dynamo/dev/reference/observability/metrics-catalog.md)

## Extracted text segment 2

- The Dynamo documentation explains that request migration lets a healthy worker continue an in-flight request after the original worker fails. [Primary source](https://docs.nvidia.com/dynamo/dev/reference/observability/metrics-catalog.md)
- The Dynamo documentation states that a partial tokenizer cache hit increments both the cached-token and uncached-token counters. [Primary source](https://docs.nvidia.com/dynamo/dev/reference/observability/metrics-catalog.md)

## Extracted text segment 3

- The source reports that every observed worker group emits all four state counts, including zeros for states with no workers. [Primary source](https://docs.nvidia.com/dynamo/dev/reference/observability/metrics-catalog.md)
- The source reports that the frontend computes model readiness from its live routing catalog at scrape time, with worker registrations and removals reflected on the next scrape. [Primary source](https://docs.nvidia.com/dynamo/dev/reference/observability/metrics-catalog.md)

## Extracted text segment 4

- Dynamo’s component request-duration histogram measures request handling through the end of the response stream. [Primary source](https://docs.nvidia.com/dynamo/dev/reference/observability/metrics-catalog.md)
- Dynamo’s backend admission metrics count requests only when at least one engine limit is configured. [Primary source](https://docs.nvidia.com/dynamo/dev/reference/observability/metrics-catalog.md)

## Extracted text segment 5

- Dynamo records shared image cache read and write latency in separate histograms grouped by outcome and payload size. [Primary source](https://docs.nvidia.com/dynamo/dev/reference/observability/metrics-catalog.md)
- Dynamo router request counters count each prefill and decode hop separately in disaggregated serving. [Primary source](https://docs.nvidia.com/dynamo/dev/reference/observability/metrics-catalog.md)

## Extracted text segment 6

- The Dynamo documentation describes per-phase routing overhead histograms that record elapsed time in milliseconds for KV routing decisions. [Primary source](https://docs.nvidia.com/dynamo/dev/reference/observability/metrics-catalog.md)
- The shared KV cache hit-rate histogram measures the fraction of a request’s blocks present in the shared cache. [Primary source](https://docs.nvidia.com/dynamo/dev/reference/observability/metrics-catalog.md)

## Extracted text segment 7

- An experimental router counter tracks ranks that fall back to TTL when their approximate LRU capacity is unavailable. [Primary source](https://docs.nvidia.com/dynamo/dev/reference/observability/metrics-catalog.md)
- The latest load-based scaling decision is exposed as a Prometheus gauge with one series per reason. The series for the current reason has a value of 1. [Primary source](https://docs.nvidia.com/dynamo/dev/reference/observability/metrics-catalog.md)

## Extracted text segment 8

- The planner records a live retune decision only after saving it to persistent state. [Primary source](https://docs.nvidia.com/dynamo/dev/reference/observability/metrics-catalog.md)
- The endpoint picker records how many prompt tokens the model server served from its KV cache for each request. [Primary source](https://docs.nvidia.com/dynamo/dev/reference/observability/metrics-catalog.md)

## Extracted text segment 9

- The Global Frontend records an SSE keep-alive as the first byte when it arrives before the first token. [Primary source](https://docs.nvidia.com/dynamo/dev/reference/observability/metrics-catalog.md)
- Dynamo's mocker simulates an inference engine and emits synthetic metrics selected by engine type. [Primary source](https://docs.nvidia.com/dynamo/dev/reference/observability/metrics-catalog.md)

## Extracted text segment 10

- Environment variables control whether metrics are emitted and how emission is configured. [Primary source](https://docs.nvidia.com/dynamo/dev/reference/observability/metrics-catalog.md)
- Dynamo supports exporting metrics to an OpenTelemetry collector via OTLP. [Primary source](https://docs.nvidia.com/dynamo/dev/reference/observability/metrics-catalog.md)
