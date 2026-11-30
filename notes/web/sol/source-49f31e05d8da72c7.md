---
type: document
title: "Checkpointing - Claude Code Docs"
resource: https://code.claude.com/docs/en/checkpointing
description: Findings from the retrieved public document.
source_sha256: 39dff7df46210cbd6d7098e5abbed02a421a2016d37bb6e8e68ad66b83022bce
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- Each prompt that starts a turn in Claude Code creates a checkpoint for restoring tracked file edits. [Primary source](https://code.claude.com/docs/en/checkpointing)
- According to the documentation, Claude Code retains file snapshots for the 100 most recent checkpoints in each session. [Primary source](https://code.claude.com/docs/en/checkpointing)
