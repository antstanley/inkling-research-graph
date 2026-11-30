---
type: document
title: "Protocol Field Handling"
resource: https://docs.nvidia.com/dynamo/dev/knowledge-base/modular-components/frontend/protocol-field-handling.md
description: Findings from the retrieved public document.
source_sha256: d95db98bfd5bb12c14304e5c63b0892715053ba9fc6a47f1d3c46588ab9700a4
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- Dynamo’s protocol field workflow uses the authoritative API contract to determine where a field appears on the wire. [Primary source](https://docs.nvidia.com/dynamo/dev/knowledge-base/modular-components/frontend/protocol-field-handling.md)
- For prompt_logprobs, the backend computes the values and Dynamo carries, aggregates, and exposes them in the response. [Primary source](https://docs.nvidia.com/dynamo/dev/knowledge-base/modular-components/frontend/protocol-field-handling.md)

## Extracted text segment 2

- Dynamo’s source-contract review compares accepted endpoints, field definitions, responses, and errors with the authoritative contract. [Primary source](https://docs.nvidia.com/dynamo/dev/knowledge-base/modular-components/frontend/protocol-field-handling.md)
- Behavioral conformance testing exercises client-visible validation, backend effects, returned values, error mapping, and stream ordering and termination. [Primary source](https://docs.nvidia.com/dynamo/dev/knowledge-base/modular-components/frontend/protocol-field-handling.md)
