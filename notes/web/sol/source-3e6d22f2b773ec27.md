---
type: document
title: "Git at any scale · Cursor"
resource: https://cursor.com/blog/git-at-any-scale
description: Findings from the retrieved public document.
source_sha256: d9e15e20261c2a6dbb4112a3f12f3e5ffe5ebdf8a7c6274040443b7fef464578
reading_scope: Full extracted publisher body
reviewed_chunks: 5
---

## Extracted text segment 1

- Git transfers repository data as packfiles during pushes and fetches, regardless of how the server stores Git objects internally. [Primary source](https://cursor.com/blog/git-at-any-scale)
- The article describes how Spokes sends packfiles to replicas in parallel and uses three-phase commit to coordinate the reference updates that publish the pushed commits. [Primary source](https://cursor.com/blog/git-at-any-scale)

## Extracted text segment 2

- Continuity rebuilds missing local Git repositories from its write-ahead log in S3. [Primary source](https://cursor.com/blog/git-at-any-scale)
- The source reports that synthetic tests with up to 100 replicas showed linear read scaling with no drop in push throughput. [Primary source](https://cursor.com/blog/git-at-any-scale)

## Extracted text segment 3

- Cursor reports that its Git hosting system acknowledges a push only after fully persisting it to the write-ahead log. [Primary source](https://cursor.com/blog/git-at-any-scale)
- The article explains that storing Git objects in a distributed key-value store can make graph traversal expensive because each lookup reveals the pointer needed for the next lookup. [Primary source](https://cursor.com/blog/git-at-any-scale)

## Extracted text segment 4

- Spokes synchronizes Git reference updates with three-phase commit after distributing packfiles to the repository hosts. [Primary source](https://cursor.com/blog/git-at-any-scale)
- Continuity uses a write-ahead log in S3 as its source of truth and reconstructs missing local repositories from that log. [Primary source](https://cursor.com/blog/git-at-any-scale)

## Extracted text segment 5

- The primary compacts Git packfiles, and replicas download the compacted packs from S3 to save CPU at the cost of bandwidth. [Primary source](https://cursor.com/blog/git-at-any-scale)
- The source reports that in synthetic tests with up to 100 replicas, read throughput scaled linearly with replica count while push throughput held steady. [Primary source](https://cursor.com/blog/git-at-any-scale)
