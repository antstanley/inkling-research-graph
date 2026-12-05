---
type: document
title: "Building channel plugins - OpenClaw"
resource: https://docs.openclaw.ai/plugins/sdk-channel-plugins
description: Findings from the retrieved public document.
source_sha256: b918a50f9f5fe2f040bd790d4f0e9922071e3300aae1e9221ba299cf79a28df7
reading_scope: Full extracted publisher body
reviewed_chunks: 5
---

## Extracted text segment 1

- The guide explains how to connect OpenClaw to a messaging platform through a channel plugin. [Primary source](https://docs.openclaw.ai/plugins/sdk-channel-plugins)
- OpenClaw core provides a shared message tool, while channel plugins handle platform-specific delivery of text, media, and polls. [Primary source](https://docs.openclaw.ai/plugins/sdk-channel-plugins)

## Extracted text segment 2

- The SDK's direct-message configuration helpers give account-specific settings precedence over inherited root settings. [Primary source](https://docs.openclaw.ai/plugins/sdk-channel-plugins)
- The queued reply delivery callback runs only after delivery to the originating channel has been confirmed. [Primary source](https://docs.openclaw.ai/plugins/sdk-channel-plugins)

## Extracted text segment 3

- The delivery lifecycle handles terminal settlement and suppresses replays even when the reply dispatcher skips the intermediate queued claim. [Primary source](https://docs.openclaw.ai/plugins/sdk-channel-plugins)
- OpenClaw loads a lightweight setup entry when a channel is disabled or unconfigured, avoiding the cost of loading the full channel runtime during onboarding. [Primary source](https://docs.openclaw.ai/plugins/sdk-channel-plugins)

## Extracted text segment 4

- The acme-chat test suite checks that configuration inspection can report token availability without materializing the secret. [Primary source](https://docs.openclaw.ai/plugins/sdk-channel-plugins)
- Provider-owned access checks for supported conversation, metadata, and attachment reads are available to verified official installed plugins. [Primary source](https://docs.openclaw.ai/plugins/sdk-channel-plugins)

## Extracted text segment 5

- OpenClaw channel adapters can declare which write actions preserve the host’s live request authority. The host separately determines which actions are eligible. [Primary source](https://docs.openclaw.ai/plugins/sdk-channel-plugins)
- The host evaluates current tool policy when it admits each scheduled message invocation. Configuration changes apply to the next invocation. [Primary source](https://docs.openclaw.ai/plugins/sdk-channel-plugins)
