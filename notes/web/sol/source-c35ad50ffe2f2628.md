---
type: document
title: "Auth credential semantics - OpenClaw"
resource: https://docs.openclaw.ai/auth-credential-semantics
description: Findings from the retrieved public document.
source_sha256: 9c387c4552d094c06030084f04145d106bc32825222f686f27df5b617347057d
reading_scope: Full extracted publisher body
reviewed_chunks: 4
---

## Extracted text segment 1

- The Gateway shares authentication rules across profile ordering, runtime credential resolution, model status probes, and doctor checks. [Primary source](https://docs.openclaw.ai/auth-credential-semantics)
- In Models settings, OAuth access-token expiry and the health of the saved sign-in are tracked separately. [Primary source](https://docs.openclaw.ai/auth-credential-semantics)

## Extracted text segment 2

- The source describes a SQLite cache that retains rows only after workers confirm committed visibility. [Primary source](https://docs.openclaw.ai/auth-credential-semantics)
- The source describes an optional OAuth validation callback that runs before credential return and before a refreshed credential is persisted or adopted. [Primary source](https://docs.openclaw.ai/auth-credential-semantics)

## Extracted text segment 3

- An OpenClaw runtime loads at most one personal credential, selected by its session. [Primary source](https://docs.openclaw.ai/auth-credential-semantics)
- A provider catalog discards results that arrive after its deadline. [Primary source](https://docs.openclaw.ai/auth-credential-semantics)

## Extracted text segment 4

- When an empty SQLite auth store has a recognized legacy auth file, OpenClaw blocks authentication only for the affected providers and their aliases. [Primary source](https://docs.openclaw.ai/auth-credential-semantics)
- OpenClaw keeps client identities and paired device tokens in a local SQLite database even when the Gateway uses PostgreSQL. [Primary source](https://docs.openclaw.ai/auth-credential-semantics)
