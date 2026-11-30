---
type: document
title: "API compatibility - Amazon Bedrock API compatibility - Amazon Bedrock"
resource: https://docs.aws.amazon.com/bedrock/latest/userguide/models-api-compatibility.html
description: Findings from the retrieved public document.
source_sha256: 1871d360db2be7640d8d6c7f961bb7f4aaab9014443fd87699102102029d0be2
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- StartAsyncInvoke returns an invocation identifier immediately and writes the result to the caller’s chosen S3 bucket when the background job finishes. [Primary source](https://docs.aws.amazon.com/bedrock/latest/userguide/models-api-compatibility.html)
- InvokeModelWithBidirectionalStream keeps a connection open so the caller can send audio while the model streams synthesized speech back. [Primary source](https://docs.aws.amazon.com/bedrock/latest/userguide/models-api-compatibility.html)
