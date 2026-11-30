---
type: document
title: "API keys - Amazon Bedrock API keys - Amazon Bedrock"
resource: https://docs.aws.amazon.com/bedrock/latest/userguide/api-keys.html
description: Findings from the retrieved public document.
source_sha256: 7d7f8ec2cb5a8db02a4a11f40ef2d6f252c96e8dd49904858ebe288949a08408
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- According to AWS, a short-term Amazon Bedrock API key inherits the permissions of the IAM principal that generated it and expires after 12 hours or when the session ends, whichever comes first. [Primary source](https://docs.aws.amazon.com/bedrock/latest/userguide/api-keys.html)
- AWS documents that a long-term Amazon Bedrock API key is tied to an IAM user and that changes to the user's attached policies change the key's permissions. [Primary source](https://docs.aws.amazon.com/bedrock/latest/userguide/api-keys.html)
