---
type: document
title: "Using uv with PyTorch | uv"
resource: https://docs.astral.sh/uv/guides/integration/pytorch/
description: Findings from the retrieved public document.
source_sha256: 334e6b50437a1f4d6d77bc8d0d9bd5b2201a48b7f670a4312ea4a6e73cd08671
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- PyTorch identifies each build's accelerator in the local version specifier. [Primary source](https://docs.astral.sh/uv/guides/integration/pytorch/)
- uv can use environment markers to select a PyTorch package index for each platform. [Primary source](https://docs.astral.sh/uv/guides/integration/pytorch/)

## Extracted text segment 2

- In automatic mode, uv checks for an installed CUDA driver and AMD and Intel GPUs to select a compatible PyTorch package index. [Primary source](https://docs.astral.sh/uv/guides/integration/pytorch/)
- uv selects the CPU-only PyTorch index when it detects no supported GPU. [Primary source](https://docs.astral.sh/uv/guides/integration/pytorch/)
