---
type: document
title: "Test suites and commands - OpenClaw"
resource: https://docs.openclaw.ai/help/testing/suites
description: Findings from the retrieved public document.
source_sha256: a29cd6e21fa5b0b127bdb9f844bd49d6e5b3c8ee4f4eb142e02010e3d34f55b6
reading_scope: Full extracted publisher body
reviewed_chunks: 5
---

## Extracted text segment 1

- The Stable Release Source Compatibility workflow rebuilds native clients from a frozen stable release and tests them against the candidate Gateway. [Primary source](https://docs.openclaw.ai/help/testing/suites)
- The documentation says PostgreSQL conformance CI runs six shards concurrently, with a 30-minute job budget for each shard. [Primary source](https://docs.openclaw.ai/help/testing/suites)

## Extracted text segment 2

- The base Vitest configuration uses forked workers on Windows and threaded workers on other platforms. [Primary source](https://docs.openclaw.ai/help/testing/suites)
- The Gateway stability suite checks that per-session queues empty after synthetic diagnostic activity. [Primary source](https://docs.openclaw.ai/help/testing/suites)

## Extracted text segment 3

- Gateway end-to-end tests default to one worker to prevent concurrent changes to shared Gateway state. [Primary source](https://docs.openclaw.ai/help/testing/suites)
- Most Control UI end-to-end suites mock the Gateway WebSocket in the browser with fixed responses. [Primary source](https://docs.openclaw.ai/help/testing/suites)

## Extracted text segment 4

- Full Release Validation runs the live prompt-cache suite under both the stable and full profiles. [Primary source](https://docs.openclaw.ai/help/testing/suites)
- The live agent cache assertions require each warm request to reuse at least 80% of the previous prompt's tokens. [Primary source](https://docs.openclaw.ai/help/testing/suites)

## Extracted text segment 5

- The Responses fixture checks the stored response’s inherited input and output so it can detect changes to the conversation prefix even when the continuation request is smaller. [Primary source](https://docs.openclaw.ai/help/testing/suites)
- The Gateway companion restarts the server within a single test process and reconnects an authenticated client while preserving state and configuration. [Primary source](https://docs.openclaw.ai/help/testing/suites)
