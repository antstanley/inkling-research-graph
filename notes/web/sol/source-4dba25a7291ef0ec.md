---
type: document
title: "Compatibility with pip | uv"
resource: https://docs.astral.sh/uv/pip/compatibility/
description: Findings from the retrieved public document.
source_sha256: a6f8fe82fabd26e2dbe7f06f9dff51f34190f716c8018b2be2ba275014acd7fd
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- uv aims to replace pip and pip-tools in common Python packaging workflows with minimal changes for existing users. [Primary source](https://docs.astral.sh/uv/pip/compatibility/)
- By default, uv prefers stable releases and considers pre-releases only after rejecting every stable candidate that satisfies the active constraints. [Primary source](https://docs.astral.sh/uv/pip/compatibility/)

## Extracted text segment 2

- uv evaluates a dependency’s Requires-Python range using only its lower bounds. [Primary source](https://docs.astral.sh/uv/pip/compatibility/)
- By default, uv uses PEP 503-normalized package names throughout its output. [Primary source](https://docs.astral.sh/uv/pip/compatibility/)
