---
type: document
title: A 32-hop citation trail from ErisInky
description: Evidence and shortest known depths for the completed depth-first traversal.
---

At the 32-hop checkpoint, the depth-first traversal followed 32 observed citations through 33 distinct reviewed documents. It starts at ErisInky and reaches OpenClaw’s sandbox configuration through the companion repository, the author’s research article, and the TokenDance bibliography. Its first branch stopped after 23 hops, then the traversal archived that branch and resumed from hop 22. [Historical path ledger](../../webcrawl/extracted/depth-first-32.tsv) [Archived branch](../../webcrawl/extracted/depth-first-attempts-32.tsv) [Current path](../../webcrawl/extracted/depth-first.tsv)

The terminal document at that checkpoint has **chain position 32** and **shortest known depth 4**. Chain position counts the citations followed on this route. Shortest known depth counts the fewest discovered hops from either seed. The runner stopped at chain position 32 and retained the terminal page’s seven outbound references, including four outside the selected path. The breadth-first queue remains independent. [Historical frontier](../../webcrawl/extracted/depth-first-frontier-32.tsv)

Each reviewed document links to its evidence note. Five notes covered selected passages during traversal and subsequently received full extracted-body review. The final notes include 13 full chunked reviews, 15 single-pass reviews of all extracted prose, and five manually reviewed repository, article, and paper notes.

| Hop | Reviewed document | Observed referrer and anchor | Shortest known depth |
| ---: | --- | --- | ---: |
| 0 | [erisinky](../../notes/github/erisinky.md) | Seed document | 0 |
| 1 | [inkling-ikv](../../notes/github/inkling-ikv.md) | [inkling-ikv](<https://github.com/Eriskii/erisinky#the-inference-paradigm-two-independent-levers>) | 1 |
| 2 | [Pre-processed KV cartridges & sparse paging](../../notes/article/inkling-ikv.md) | [Pre-Processed KV Cartridges & Sparse Paging](<https://github.com/Eriskii/inkling-ikv#inkling-ikv>) | 0 |
| 3 | [TokenDance: Scaling Multi-Agent LLM Serving via Collective KV Cache Sharing](../../notes/papers/tokendance.md) | [TokenDance](<https://eriskii.net/research/inkling-ikv#how-did-we-get-here>) | 1 |
| 4 | [OpenClaw project](../../notes/web/openclaw.md) | [OpenClaw contributors (2026)](<https://arxiv.org/html/2604.03143v1#bib.bib24>) | 2 |
| 5 | [OpenClaw documentation](../../notes/web/sol/source-8b958b195f0c5a10.md) | [Docs](<https://github.com/openclaw/openclaw>) | 3 |
| 6 | [Platforms - OpenClaw](../../notes/web/sol/source-9eb6584637ccdec6.md) | [Platforms macOS, Windows, iOS, Android, nodes, and web surfaces.](<https://docs.openclaw.ai/#browse-docs>) | 3 |
| 7 | [Install - OpenClaw](../../notes/web/sol/source-8f6ae2f941a2a4b2.md) | [Install overview](<https://docs.openclaw.ai/platforms#related>) | 3 |
| 8 | [Setup - OpenClaw](../../notes/web/sol/source-fc9c2b37ae09ccc5.md) | [Setup](<https://docs.openclaw.ai/install#from-source>) | 3 |
| 9 | [Getting started - OpenClaw](../../notes/web/sol/source-35378b853faa8921.md) | [Getting Started](<https://docs.openclaw.ai/start/setup>) | 3 |
| 10 | [Overview - OpenClaw](../../notes/web/sol/source-9d5922c2ac060c5c.md) | [Browse tools Browser, exec, web search, skills, and plugins.](<https://docs.openclaw.ai/start/getting-started#what-to-do-next>) | 3 |
| 11 | [Model providers - OpenClaw](../../notes/web/sol/source-765866245bcc1fc2.md) | [model provider](<https://docs.openclaw.ai/tools#troubleshoot-missing-tools>) | 3 |
| 12 | [Models CLI - OpenClaw](../../notes/web/sol/source-a33e7bf926eb475c.md) | [Models](<https://docs.openclaw.ai/concepts/model-providers>) | 3 |
| 13 | [Slash commands - OpenClaw](../../notes/web/sol/source-f4da0defa401e7f6.md) | [Slash commands](<https://docs.openclaw.ai/concepts/models#%2Fmodel-in-chat>) | 3 |
| 14 | [Skills - OpenClaw](../../notes/web/sol/source-7b31737420ddc694.md) | [Skills How skill slash commands are registered and gated.](<https://docs.openclaw.ai/tools/slash-commands#related>) | 3 |
| 15 | [Multiplayer - OpenClaw](../../notes/web/sol/source-2e90764bba74c387.md) | [one trust domain](<https://docs.openclaw.ai/tools/skills#ownership-and-sharing>) | 3 |
| 16 | [Why OpenClaw - OpenClaw](../../notes/web/sol/source-eccfa9f3aecf3033.md) | [Why OpenClaw: working together](<https://docs.openclaw.ai/start/multiplayer#related>) | 3 |
| 17 | [Control UI - OpenClaw](../../notes/web/sol/source-843f34d68c365501.md) | [Control UI](<https://docs.openclaw.ai/start/why-openclaw#working-together>) | 3 |
| 18 | [TUI - OpenClaw](../../notes/web/sol/source-d0e8bd20ee421ec7.md) | [TUI](<https://docs.openclaw.ai/web/control-ui#related>) | 3 |
| 19 | [CLI reference - OpenClaw](../../notes/web/sol/source-1c94e041aa129be8.md) | [CLI Reference](<https://docs.openclaw.ai/web/tui#related>) | 3 |
| 20 | [Configuration - OpenClaw](../../notes/web/sol/source-4ddc0690c3356fd0.md) | [Configuration](<https://docs.openclaw.ai/cli#related>) | 3 |
| 21 | [Gateway runbook - OpenClaw](../../notes/web/sol/source-5d4c758348ef046a.md) | [Gateway runbook](<https://docs.openclaw.ai/gateway/configuration#related>) | 3 |
| 22 | [Configuration — gateway - OpenClaw](../../notes/web/sol/source-fd021eada97d6985.md) | [resource profile configuration](<https://docs.openclaw.ai/gateway#resource-profile-and-worker-diagnostics>) | 4 |
| 23 | [Configuration reference - OpenClaw](../../notes/web/sol/source-72a9508ca90ab51d.md) | [Configuration reference](<https://docs.openclaw.ai/gateway/config-gateway>) | 4 |
| 24 | [Configuration — agents - OpenClaw](../../notes/web/sol/source-024ad0831f3fb04f.md) | [Configuration - agents](<https://docs.openclaw.ai/gateway/configuration-reference#agent-defaults%2C-multi-agent%2C-sessions%2C-and-messages>) | 4 |
| 25 | [Configuration — per-agent entries and multi-agent routing - OpenClaw](../../notes/web/sol/source-57a4f5253b5c6550.md) | [Configuration — per-agent entries and multi-agent routing](<https://docs.openclaw.ai/gateway/config-agents#what-each-page-covers>) | 5 |
| 26 | [Configuration — cross-agent, session, and subagent tools - OpenClaw](../../notes/web/sol/source-38e48706e031da4c.md) | [send-only configuration](<https://docs.openclaw.ai/gateway/config-agents/entries-and-multi-agent#agents.entries-(per-agent-overrides)>) | 5 |
| 27 | [Security trust model - OpenClaw](../../notes/web/sol/source-113b0aba40266606.md) | [Security trust model](<https://docs.openclaw.ai/gateway/config-tools/sessions-and-subagents#per-agent-send-only-access>) | 4 |
| 28 | [Gateway exposure runbook - OpenClaw](../../notes/web/sol/source-70cc6e125a6b994a.md) | [Gateway exposure runbook](<https://docs.openclaw.ai/gateway/security/trust-model#scope%3A-one-trust-boundary-per-gateway>) | 3 |
| 29 | [Security - OpenClaw](../../notes/web/sol/source-3a5eec5af2980a4a.md) | [Security](<https://docs.openclaw.ai/gateway/security/exposure-runbook>) | 3 |
| 30 | [Tool and agent permissions - OpenClaw](../../notes/web/sol/source-a042b1b170b173c7.md) | [cross-provider messaging restrictions](<https://docs.openclaw.ai/gateway/security>) | 4 |
| 31 | [Sandboxing - OpenClaw](../../notes/web/sol/source-2ad27f91521b8681.md) | [Sandboxing](<https://docs.openclaw.ai/gateway/security/tool-permissions#sandboxing>) | 3 |
| 32 | [Configuration — agent sandboxing - OpenClaw](../../notes/web/sol/source-c26733d6d8158be5.md) | [Sandbox configuration](<https://docs.openclaw.ai/gateway/sandboxing#related>) | 4 |
