---
type: document
title: "PostgreSQL operator guide - OpenClaw"
resource: https://docs.openclaw.ai/gateway/postgresql
description: Findings from the retrieved public document.
source_sha256: db37927596e43688f8ce39495396d2b3bc4107b9b5f1fd07b2704eb6090993c6
reading_scope: Full extracted publisher body
reviewed_chunks: 7
---

## Extracted text segment 1

- The Gateway operator guide covers PostgreSQL provisioning for a single Gateway, migration of existing data, and operation of the resulting installation. [Primary source](https://docs.openclaw.ai/gateway/postgresql)
- Each PostgreSQL-backed Gateway store keeps a local SQLite anchor that records its store UUID and server namespace. The anchor and its matching PostgreSQL data form one recovery unit. [Primary source](https://docs.openclaw.ai/gateway/postgresql)

## Extracted text segment 2

- Each worker isolate caches up to two idle PostgreSQL connections across all stores. [Primary source](https://docs.openclaw.ai/gateway/postgresql)
- The source reports that all synthetic workload runs with bounded connection retention completed without connection-limit errors. [Primary source](https://docs.openclaw.ai/gateway/postgresql)

## Extracted text segment 3

- OpenClaw creates each store when its owner first opens it. [Primary source](https://docs.openclaw.ai/gateway/postgresql)
- Workboard, Logbook, and Team Reports can each choose SQLite or PostgreSQL independently. [Primary source](https://docs.openclaw.ai/gateway/postgresql)

## Extracted text segment 4

- During a live backup, OpenClaw exports each PostgreSQL store from its own read-only snapshot while the Gateway continues serving. [Primary source](https://docs.openclaw.ai/gateway/postgresql)
- OpenClaw publishes the recovered configuration only after every restored store and its matching anchor pass verification. [Primary source](https://docs.openclaw.ai/gateway/postgresql)

## Extracted text segment 5

- OpenClaw 2026.11.5 adds PostgreSQL support for shared state and agent stores. [Primary source](https://docs.openclaw.ai/gateway/postgresql)
- The source reports that the SQLite-to-PostgreSQL 17 migration moved populated shared and agent stores while retaining recoverable SQLite copies. [Primary source](https://docs.openclaw.ai/gateway/postgresql)

## Extracted text segment 6

- PostgreSQL memory vector search uses stored binary sketches to shortlist candidates by Hamming distance, then reranks them using exact float32 cosine comparisons through pgvector. [Primary source](https://docs.openclaw.ai/gateway/postgresql)
- The source reports that its 64-session PostgreSQL 17 benchmark completed all 320 turns at 5.04 turns per second, with a 95th-percentile turn latency of 16.86 seconds. [Primary source](https://docs.openclaw.ai/gateway/postgresql)

## Extracted text segment 7

- OpenClaw attempts to refresh PostgreSQL planner statistics after committing verified data during a database port. [Primary source](https://docs.openclaw.ai/gateway/postgresql)
- A reverse port to SQLite preserves writes accepted after the earlier migration to PostgreSQL. [Primary source](https://docs.openclaw.ai/gateway/postgresql)
