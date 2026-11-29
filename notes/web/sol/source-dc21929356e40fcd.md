---
type: document
title: "Config and migration repairs - OpenClaw"
resource: https://docs.openclaw.ai/gateway/doctor/config-migrations
description: Findings from the retrieved public document.
source_sha256: 9df80ebc41416a2a9d6f3bfd68e0a1dc5d8f80ef529b6e2c79986db7bffc12cb
reading_scope: Full extracted publisher body
reviewed_chunks: 8
---

## Extracted text segment 1

- Doctor runs known configuration migrations before removing unrecognized keys, including during updates. [Primary source](https://docs.openclaw.ai/gateway/doctor/config-migrations)
- Doctor reads each agent’s models.json with the same support for line comments and trailing commas as the model loader. [Primary source](https://docs.openclaw.ai/gateway/doctor/config-migrations)

## Extracted text segment 2

- Memory flushes use the active session model and follow that model’s usual fallback chain. [Primary source](https://docs.openclaw.ai/gateway/doctor/config-migrations)
- Doctor writes and verifies the converted job and context data before removing legacy configuration or archiving files. [Primary source](https://docs.openclaw.ai/gateway/doctor/config-migrations)

## Extracted text segment 3

- Doctor upgrades supported Telegram SQLite update offsets from versions 1 and 2 to version 3 after saving a verified backup. [Primary source](https://docs.openclaw.ai/gateway/doctor/config-migrations)
- Doctor assigns ownerless cron jobs to the historical default agent before retiring the legacy roster's default marker. [Primary source](https://docs.openclaw.ai/gateway/doctor/config-migrations)

## Extracted text segment 4

- Doctor normalizes legacy execution approval policies from SQLite and imported JSON, assigning stable IDs to allowlist entries converted from strings. [Primary source](https://docs.openclaw.ai/gateway/doctor/config-migrations)
- Doctor backs up the SQLite database before adding missing nullable provenance columns, even when the numeric schema version is already current. [Primary source](https://docs.openclaw.ai/gateway/doctor/config-migrations)

## Extracted text segment 5

- Doctor creates a verified private SQLite backup before rewriting a source database during ACP metadata migration. [Primary source](https://docs.openclaw.ai/gateway/doctor/config-migrations)
- Doctor copies previously inherited Voice Call realtime provider settings into Talk configuration while giving explicit Talk settings precedence. [Primary source](https://docs.openclaw.ai/gateway/doctor/config-migrations)

## Extracted text segment 6

- The OpenClaw 2026.9.2 update process applies shared-state schema migrations before publishing the new schema version. [Primary source](https://docs.openclaw.ai/gateway/doctor/config-migrations)
- The July 2026 config upgrade replay checks that a second Doctor repair pass leaves the configuration file byte-for-byte identical. [Primary source](https://docs.openclaw.ai/gateway/doctor/config-migrations)

## Extracted text segment 7

- Doctor automatically migrates legacy single-file configurations when the shared migration transforms yield a fully valid result. [Primary source](https://docs.openclaw.ai/gateway/doctor/config-migrations)
- Doctor retains the original configuration in a five-slot backup ring before writing a validated repair. [Primary source](https://docs.openclaw.ai/gateway/doctor/config-migrations)

## Extracted text segment 8

- Doctor updates legacy MCP transport settings in both server maps and gives precedence to any transport already configured. [Primary source](https://docs.openclaw.ai/gateway/doctor/config-migrations)
- Doctor migrates per-agent memory search settings in both legacy agent lists and newer keyed agent entries. [Primary source](https://docs.openclaw.ai/gateway/doctor/config-migrations)
