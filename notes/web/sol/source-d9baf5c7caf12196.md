---
type: document
title: "Environments in managed agents"
resource: https://aistudio.google.com/docs/agent-environment.md
description: Findings from the retrieved public document.
source_sha256: 90cd7c542efdb79f0f14542f9fc510aab7e4a8c658627eeacf3ac90f614fef23
reading_scope: Full extracted publisher body
reviewed_chunks: 8
---

## Extracted text segment 1

- Managed agents use isolated Linux sandboxes to run code and retain files. [Primary source](https://aistudio.google.com/docs/agent-environment.md)
- Passing an existing environment ID reuses the sandbox across interactions and preserves its files and installed packages. [Primary source](https://aistudio.google.com/docs/agent-environment.md)

## Extracted text segment 2

- A single environment configuration can mount Git repositories, Cloud Storage files or directories, and inline text in the sandbox. [Primary source](https://aistudio.google.com/docs/agent-environment.md)
- An agent sandbox can use hooks to enforce security controls or run automated checks when tools execute. [Primary source](https://aistudio.google.com/docs/agent-environment.md)

## Extracted text segment 3

- The Ubuntu sandbox retains packages installed during an interaction when the same environment ID is reused. [Primary source](https://aistudio.google.com/docs/agent-environment.md)
- Interaction-level environment variables are available to shell commands, build steps, and other processes the agent starts. [Primary source](https://aistudio.google.com/docs/agent-environment.md)

## Extracted text segment 4

- A network allowlist limits outbound requests to domains that match its rules. [Primary source](https://aistudio.google.com/docs/agent-environment.md)
- The sandbox receives a placeholder for a credential reference, and the egress proxy substitutes the secret only for outbound requests to trusted domains. [Primary source](https://aistudio.google.com/docs/agent-environment.md)

## Extracted text segment 5

- Disabling networking in a remote agent environment blocks all outbound network access. [Primary source](https://aistudio.google.com/docs/agent-environment.md)
- Updating the network configuration of an existing agent environment replaces all prior network rules while preserving its filesystem state. [Primary source](https://aistudio.google.com/docs/agent-environment.md)

## Extracted text segment 6

- The documentation states that sandbox environments are automatically snapshotted and stopped after 15 minutes of inactivity. [Primary source](https://aistudio.google.com/docs/agent-environment.md)
- The Environments API can list sandbox session IDs to help clients recover session state after a connection drops during a long-running task. [Primary source](https://aistudio.google.com/docs/agent-environment.md)

## Extracted text segment 7

- The environment files API streams the raw bytes of an individual file when its contents are requested. [Primary source](https://aistudio.google.com/docs/agent-environment.md)
- Resumable uploads divide a file into chunks that can be retried individually after a transfer failure. [Primary source](https://aistudio.google.com/docs/agent-environment.md)

## Extracted text segment 8

- Managed agents can run tools on infrastructure the user controls through a self-hosted sandbox that connects over outbound HTTPS. [Primary source](https://aistudio.google.com/docs/agent-environment.md)
- The documentation says inactive offline environments expire after seven days through automatic cleanup. [Primary source](https://aistudio.google.com/docs/agent-environment.md)
