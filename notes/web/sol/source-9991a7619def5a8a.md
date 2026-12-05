---
type: document
title: "Let OpenClaw pay for its own inference in sats (l402-bridge, open source) - Build & Showcase - OpenClaw Community"
resource: https://community.openclaw.ai/t/let-openclaw-pay-for-its-own-inference-in-sats-l402-bridge-open-source/542
description: Findings from the retrieved public document.
source_sha256: db2e703a0d04271edd5b83763178088a1008f5749c764edaf9b5637d26c4b84f
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- When an inference provider returns a Lightning invoice with HTTP 402, l402-bridge pays through Nostr Wallet Connect, caches the paid token, and retries the request. [Primary source](https://community.openclaw.ai/t/let-openclaw-pay-for-its-own-inference-in-sats-l402-bridge-open-source/542)
- Lampo reports that a mainnet DeepSeek V4 Flash request took 13.8 seconds including payment, and the next request reused the purchased bundle in under a second. [Primary source](https://community.openclaw.ai/t/let-openclaw-pay-for-its-own-inference-in-sats-l402-bridge-open-source/542)
