---
type: document
title: "Actions Runner Controller - GitHub Docs"
resource: https://docs.github.com/en/actions/concepts/runners/actions-runner-controller
description: Findings from the retrieved public document.
source_sha256: c80f491c3fa934145dbc255d0f57ce7c65376458eb3d09a7fa31e4f7d2055ad3
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- Actions Runner Controller uses Kubernetes to manage self-hosted GitHub Actions runners and automatically adjusts runner scale sets based on how many workflows are running. [Primary source](https://docs.github.com/en/actions/concepts/runners/actions-runner-controller)
- According to the documentation, GitHub Actions unassigns a job after 24 hours if no runner accepts it. [Primary source](https://docs.github.com/en/actions/concepts/runners/actions-runner-controller)

## Extracted text segment 2

- Actions Runner Controller ships as two Helm charts and one container image, with both charts published exclusively as OCI packages. [Primary source](https://docs.github.com/en/actions/concepts/runners/actions-runner-controller)
- A runner scale set can use multiple labels to give workflows more options for routing jobs. [Primary source](https://docs.github.com/en/actions/concepts/runners/actions-runner-controller)
