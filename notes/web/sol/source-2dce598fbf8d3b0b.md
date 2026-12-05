---
type: document
title: "Multiple folders for one agent - OpenClaw"
resource: https://docs.openclaw.ai/gateway/sandboxing/multiple-folders-for-one-agent
description: Findings from the retrieved public document.
source_sha256: fdc56284e71f90ffb270f4be0f35e023886342413cf452cc9de5ec2df72ee5dc
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- OpenClaw uses Docker bind mounts to give a sandboxed agent access to additional host folders, with read-only or read-write access set per mount. [Primary source](https://docs.openclaw.ai/gateway/sandboxing/multiple-folders-for-one-agent)
- OpenClaw resolves bind source paths through their deepest existing ancestor before checking allowed roots and blocked paths, so it can detect symlink escapes even when the final path component does not exist. [Primary source](https://docs.openclaw.ai/gateway/sandboxing/multiple-folders-for-one-agent)
