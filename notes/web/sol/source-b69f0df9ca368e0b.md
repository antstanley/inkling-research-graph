---
type: document
title: "Configuration — GitHub identity for agent tools - OpenClaw"
resource: https://docs.openclaw.ai/gateway/config-tools/github-identity
description: Findings from the retrieved public document.
source_sha256: 6813b248b6bfd24670c6dca13a12364ce440ee8c721b933045dd2ee78db95f67
reading_scope: Full extracted publisher body
reviewed_chunks: 5
---

## Extracted text segment 1

- The Gateway checks the requester’s session and project access before filing an issue using the agent’s selected GitHub account. [Primary source](https://docs.openclaw.ai/gateway/config-tools/github-identity)
- For a session read targeting a single repository, GitHub App admission and the installation token are limited to that repository. [Primary source](https://docs.openclaw.ai/gateway/config-tools/github-identity)

## Extracted text segment 2

- OpenClaw sandboxes exclude managed GitHub credentials by default. A per-agent opt-in enables access in that agent’s Docker or Podman sandbox. [Primary source](https://docs.openclaw.ai/gateway/config-tools/github-identity)
- The Gateway checks contribution to a publisher-authored pull request using numeric GitHub account IDs on the current pull request head. [Primary source](https://docs.openclaw.ai/gateway/config-tools/github-identity)

## Extracted text segment 3

- When the PR base matches an accessible registered project, workspace preparation reuses that project's shared Git history, including for PRs from forks. [Primary source](https://docs.openclaw.ai/gateway/config-tools/github-identity)
- Preparing the same PR head again after successful preparation preserves edits made in the meantime. [Primary source](https://docs.openclaw.ai/gateway/config-tools/github-identity)

## Extracted text segment 4

- The Gateway uses durable request IDs and checks the remote branch and pull request to avoid duplicating publication effects after a restart or lost response. [Primary source](https://docs.openclaw.ai/gateway/config-tools/github-identity)
- OpenClaw requires the original requester to have full operator write authority to publish newly authored changes to GitHub Actions workflow definitions. [Primary source](https://docs.openclaw.ai/gateway/config-tools/github-identity)

## Extracted text segment 5

- The Gateway rejects a publication push if the remote branch changes after the Gateway checks its state. [Primary source](https://docs.openclaw.ai/gateway/config-tools/github-identity)
- With sandbox GitHub access enabled, OpenClaw mounts the agent’s selected GitHub profile read-only to protect it from modification. [Primary source](https://docs.openclaw.ai/gateway/config-tools/github-identity)
