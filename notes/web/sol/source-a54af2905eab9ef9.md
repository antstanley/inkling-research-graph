---
type: document
title: "Enterprise Managed Auth for connectors - Claude.ai Documentation"
resource: https://claude.com/docs/connectors/building/enterprise-managed-auth
description: Findings from the retrieved public document.
source_sha256: 33fd1fca0af191bfd35d17de0e82f5a997be499eb5d8735ce954491ef59b2030
reading_scope: Full extracted publisher body
reviewed_chunks: 3
---

## Extracted text segment 1

- Enterprise Managed Auth lets organizations connect Claude users to an MCP server without prompting each user for OAuth consent. [Primary source](https://claude.com/docs/connectors/building/enterprise-managed-auth)
- The authorization server validates a signed identity assertion and returns an OAuth access token. [Primary source](https://claude.com/docs/connectors/building/enterprise-managed-auth)

## Extracted text segment 2

- The source states that each Claude-issued identity assertion expires within one minute. [Primary source](https://claude.com/docs/connectors/building/enterprise-managed-auth)
- According to the source, after a user is removed from a Claude organization, the remaining lifetime of an already-issued access token limits how long that token can still grant access. [Primary source](https://claude.com/docs/connectors/building/enterprise-managed-auth)

## Extracted text segment 3

- Claude uses the setup access token once and does not retain it. [Primary source](https://claude.com/docs/connectors/building/enterprise-managed-auth)
- An issuer already registered to another customer’s workspace is rejected during express admin setup. [Primary source](https://claude.com/docs/connectors/building/enterprise-managed-auth)
