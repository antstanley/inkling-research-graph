---
type: document
title: "Managed worktrees - OpenClaw"
resource: https://docs.openclaw.ai/concepts/managed-worktrees
description: Findings from the retrieved public document.
source_sha256: b72a65f6af94d1f68928e137957c4c333f20b25575338979691259319fa3a7d6
reading_scope: Full extracted publisher body
reviewed_chunks: 13
---

## Extracted text segment 1

- OpenClaw gives each agent task in a managed worktree its own Git branch and checkout outside the source repository. [Primary source](https://docs.openclaw.ai/concepts/managed-worktrees)
- OpenClaw can start the first model turn before checkout finishes by preparing prompt files from the selected Git commit in the final worktree directory. [Primary source](https://docs.openclaw.ai/concepts/managed-worktrees)

## Extracted text segment 2

- Sandbox preparation retains up to four recently used generations per repository and private template root across runtime identities. [Primary source](https://docs.openclaw.ai/concepts/managed-worktrees)
- OpenClaw applies changes to worktreeRoot to new allocations and retains the recorded paths of existing registered worktrees for reuse and cleanup. [Primary source](https://docs.openclaw.ai/concepts/managed-worktrees)

## Extracted text segment 3

- OpenClaw applies a shared cap to live managed worktrees and pending creations across agents, repositories, and owners that use the same state directory. [Primary source](https://docs.openclaw.ai/concepts/managed-worktrees)
- OpenClaw automatically accelerates new managed worktrees on supported filesystems. On Linux it uses Btrfs snapshots or per-file XFS reflinks. [Primary source](https://docs.openclaw.ai/concepts/managed-worktrees)

## Extracted text segment 4

- Concurrent worktree requests share a single initial template build and retain the ready template while each request clones it independently. [Primary source](https://docs.openclaw.ai/concepts/managed-worktrees)
- Private Git index copies for template checkouts use native copy-on-write where supported, including on APFS, and fall back to independent byte copies. [Primary source](https://docs.openclaw.ai/concepts/managed-worktrees)

## Extracted text segment 5

- OpenClaw combines the directory lists from selected sparse source profiles into a sorted union. [Primary source](https://docs.openclaw.ai/concepts/managed-worktrees)
- OpenClaw checks available disk space on every affected volume and reserves 4 GiB per volume in addition to its allocation estimates. [Primary source](https://docs.openclaw.ai/concepts/managed-worktrees)

## Extracted text segment 6

- The source describes Git pack consolidation that processes promisor packs separately from ordinary packs. [Primary source](https://docs.openclaw.ai/concepts/managed-worktrees)
- The source says Git publishes a verified replacement pack before maintenance retires the original packs. [Primary source](https://docs.openclaw.ai/concepts/managed-worktrees)

## Extracted text segment 7

- OpenClaw provisions ignored files into new worktrees only if Git also reports them as untracked. [Primary source](https://docs.openclaw.ai/concepts/managed-worktrees)
- When a required snapshot exceeds available capacity, OpenClaw preserves the checkout during ordinary removal and cap eviction. [Primary source](https://docs.openclaw.ai/concepts/managed-worktrees)

## Extracted text segment 8

- Archiving commits the session’s archive state before responding, then starts background cleanup for a newly archived session with a bound checkout. [Primary source](https://docs.openclaw.ai/concepts/managed-worktrees)
- OpenClaw documents a 30-day recovery window for snapshots of both clean and dirty worktrees. [Primary source](https://docs.openclaw.ai/concepts/managed-worktrees)

## Extracted text segment 9

- The source says OpenClaw retains worktree snapshots for restoration for 30 days, then deletes the snapshot reference and registry row. [Primary source](https://docs.openclaw.ai/concepts/managed-worktrees)
- OpenClaw applies automatic scratch expiry only within declared scratch roots. [Primary source](https://docs.openclaw.ai/concepts/managed-worktrees)

## Extracted text segment 10

- Capacity eviction requires a successful recovery snapshot before removing a checkout. [Primary source](https://docs.openclaw.ai/concepts/managed-worktrees)
- OpenClaw preserves the completed recovery capture if checkout deletion fails or is interrupted. [Primary source](https://docs.openclaw.ai/concepts/managed-worktrees)

## Extracted text segment 11

- When a clean source template is available, OpenClaw restores a worktree by applying the saved differences as unstaged changes and untracked files. [Primary source](https://docs.openclaw.ai/concepts/managed-worktrees)
- OpenClaw limits ordinary snapshot retirement to cases where the retained source has an identical Git tree and preserves the snapshot parent's history. [Primary source](https://docs.openclaw.ai/concepts/managed-worktrees)

## Extracted text segment 12

- The Control UI lets users create, remove, restore, and run garbage collection on managed worktrees from Settings. [Primary source](https://docs.openclaw.ai/concepts/managed-worktrees)
- With a local Gateway running, garbage collection runs in the background, and clients can poll the job receipt for progress. [Primary source](https://docs.openclaw.ai/concepts/managed-worktrees)

## Extracted text segment 13

- Workboard can give a card its own managed Git worktree and reuse that checkout across dispatches, preserving its original base ref and local work. [Primary source](https://docs.openclaw.ai/concepts/managed-worktrees)
- Linked Git worktrees share the base checkout's shallow history boundary, so a change to that boundary affects all linked worktrees. [Primary source](https://docs.openclaw.ai/concepts/managed-worktrees)
