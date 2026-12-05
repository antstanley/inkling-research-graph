---
type: document
title: "Cloud Workers - OpenClaw"
resource: https://docs.openclaw.ai/gateway/cloud-workers
description: Findings from the retrieved public document.
source_sha256: 32eaf19b103ded9cddd20910d40230b02ef81737a99a43116d1188af84525ce4
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- Gateway Cloud workers run coding tasks on disposable machines, while the Gateway retains the session transcript and accepted workspace changes. [Primary source](https://docs.openclaw.ai/gateway/cloud-workers)
- A later cloud session can reuse a matching ready worker or start from a compatible snapshot. [Primary source](https://docs.openclaw.ai/gateway/cloud-workers)

## Extracted text segment 2

- OpenClaw uses fixed lease IDs to prevent duplicate allocations after an interrupted dispatch. [Primary source](https://docs.openclaw.ai/gateway/cloud-workers)
- A worker lease ends at whichever deadline comes first, its total lifetime from creation or its inactivity timeout. [Primary source](https://docs.openclaw.ai/gateway/cloud-workers)
