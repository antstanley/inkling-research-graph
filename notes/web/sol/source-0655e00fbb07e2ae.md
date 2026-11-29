---
type: document
title: "openclaw/SECURITY.md at main · openclaw/openclaw · GitHub"
resource: https://github.com/openclaw/openclaw/blob/main/SECURITY.md
description: Findings from the retrieved public document.
source_sha256: c4b2bd1345c8a0650179d68fc202a5a0b958a0c57668040ae8c0624f05013695
reading_scope: Full extracted publisher body
reviewed_chunks: 3
---

## Extracted text segment 1

- OpenClaw’s security policy gives researchers a private disclosure path and describes the trust model maintainers use to triage reports. [Primary source](https://github.com/openclaw/openclaw/blob/main/SECURITY.md)
- The policy recommends separate agents or separate gateway or host trust boundaries when operators need isolation. [Primary source](https://github.com/openclaw/openclaw/blob/main/SECURITY.md)

## Extracted text segment 2

- OpenClaw treats authenticated callers as trusted operators of the gateway they access. [Primary source](https://github.com/openclaw/openclaw/blob/main/SECURITY.md)
- OpenClaw's bundled QuickJS-WASI executor runs code in a separate WebAssembly guest and enforces limits on guest memory and execution. [Primary source](https://github.com/openclaw/openclaw/blob/main/SECURITY.md)

## Extracted text segment 3

- OpenClaw distinguishes who may trigger the agent from what supplemental context the model receives. Channel implementations vary in how they filter that context. [Primary source](https://github.com/openclaw/openclaw/blob/main/SECURITY.md)
- OpenClaw loads plugins into the Gateway process, where they can run with the same operating system privileges as OpenClaw. [Primary source](https://github.com/openclaw/openclaw/blob/main/SECURITY.md)
