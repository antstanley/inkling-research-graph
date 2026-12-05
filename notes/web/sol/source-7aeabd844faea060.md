---
type: document
title: "GitHub - actions/scaleset: Go client for GitHub Actions Runner Scale Set APIs - build custom autoscaling solutions for self-hosted runners · GitHub"
resource: https://github.com/actions/scaleset
description: Findings from the retrieved public document.
source_sha256: bd8fc0fa7493f2cee648e022dfc47d51c4be5c8f5b360ae60189c40aac3e5a85
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- The repository provides a standalone Go client that lets infrastructure teams build custom autoscaling for GitHub Actions runners. [Primary source](https://github.com/actions/scaleset)
- The documentation identifies TotalAssignedJobs as the scaling signal because it counts both jobs waiting for a runner and jobs already running. [Primary source](https://github.com/actions/scaleset)

## Extracted text segment 2

- WithRequestRetry gives a single SDK call its own retry policy by passing a copy of the client's configuration to the callback. [Primary source](https://github.com/actions/scaleset)
- RequestResponseError captures the final HTTP response and keeps an independent in-memory reader for the response body. [Primary source](https://github.com/actions/scaleset)
