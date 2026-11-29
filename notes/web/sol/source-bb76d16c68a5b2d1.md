---
type: document
title: "Shared secret store and egress proxy - OpenClaw"
resource: https://docs.openclaw.ai/gateway/secrets/secret-store-and-egress
description: Findings from the retrieved public document.
source_sha256: e89d3bed92eb76a9e961165d3e865d96f4429f36e6b5c1e1059ba86b7462e2ae
reading_scope: Full extracted publisher body
reviewed_chunks: 3
---

## Extracted text segment 1

- The Gateway's loopback proxy substitutes secret values into outbound requests just before they leave, keeping plaintext out of the subprocess environment. [Primary source](https://docs.openclaw.ai/gateway/secrets/secret-store-and-egress)
- The proxy authorizes the normalized destination hostname before decrypting the sentinel. [Primary source](https://docs.openclaw.ai/gateway/secrets/secret-store-and-egress)

## Extracted text segment 2

- The proxy scans request bodies regardless of MIME type and substitutes sentinels in place for buffered uploads. [Primary source](https://docs.openclaw.ai/gateway/secrets/secret-store-and-egress)
- The Crabbox plugin lets an application running in a Linux lease call an OpenAI-compatible API while keeping the credential on the host. [Primary source](https://docs.openclaw.ai/gateway/secrets/secret-store-and-egress)

## Extracted text segment 3

- The source states that cancellation and timeout revoke credential access immediately, even while command cleanup is still underway. [Primary source](https://docs.openclaw.ai/gateway/secrets/secret-store-and-egress)
- The source describes the configuration env block as treating values literally and preserving existing environment variables. [Primary source](https://docs.openclaw.ai/gateway/secrets/secret-store-and-egress)
