---
type: document
title: "Models CLI - OpenClaw"
resource: https://docs.openclaw.ai/concepts/models
description: Findings from the retrieved public document.
source_sha256: 42fe340e777f605261158a1359a1dd2181d6ffe1010f967d34d48eb6a64aa4fc
reading_scope: Full extracted publisher body
reviewed_chunks: 4
---

## Extracted text segment 1

- An OpenClaw model reference identifies the provider and model. [Primary source](https://docs.openclaw.ai/concepts/models)
- OpenClaw rotates authentication profiles within the current provider before trying the next fallback model. [Primary source](https://docs.openclaw.ai/concepts/models)
- OpenClaw can use a separate, lower-cost model for short internal tasks such as dashboard titles and transcript summaries. [Primary source](https://docs.openclaw.ai/concepts/models)

## Extracted text segment 2

- The Gateway prepares a shared model catalog for the CLI, the /models command, the Control UI, and native apps. [Primary source](https://docs.openclaw.ai/concepts/models)
- According to the source, an ordinary catalog request returns published rows immediately and refreshes a provider in the background when its live list is older than 15 minutes and its response cache has expired. [Primary source](https://docs.openclaw.ai/concepts/models)
- A nonempty default model allowlist governs manual selection through /model, session overrides, and --model. A per-agent allowlist replaces the default for that agent. [Primary source](https://docs.openclaw.ai/concepts/models)

## Extracted text segment 3

- OpenClaw model allowlists support trailing wildcards that can cover an entire provider, a namespace, or a model ID prefix. [Primary source](https://docs.openclaw.ai/concepts/models)
- The Control UI can offer multiple runtimes for the same model. The Gateway checks each additional runtime against the account, route, and enabled harness. [Primary source](https://docs.openclaw.ai/concepts/models)
- OpenClaw applies unscoped model selections to the current session by default. Updating an agent or global default requires owner or admin authority. [Primary source](https://docs.openclaw.ai/concepts/models)

## Extracted text segment 4

- OpenClaw scans OpenRouter’s public catalog of free models and can test candidates for tool and image support. [Primary source](https://docs.openclaw.ai/concepts/models)
- OpenClaw documentation says the Gateway checks for model metadata at startup and at most every six hours thereafter. It prepares updates in the background and publishes model rows and prices together. [Primary source](https://docs.openclaw.ai/concepts/models)
- Hosted catalog updates can add or update models only for providers declared by installed plugin manifests. [Primary source](https://docs.openclaw.ai/concepts/models)
