---
type: document
title: "Buckets · Hugging Face"
resource: https://huggingface.co/docs/huggingface_hub/en/guides/buckets
description: Findings from the retrieved public document.
source_sha256: 3453e781c668de5e338597c5274955b60aa6666684464c4fae1cb64cf97ccfa0
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- Hugging Face Buckets use the Xet backend to provide S3-like object storage with content-addressable deduplication. [Primary source](https://huggingface.co/docs/huggingface_hub/en/guides/buckets)
- A failed batch_bucket_files call can leave some uploads, copies, or deletions completed because the operation is non-transactional. [Primary source](https://huggingface.co/docs/huggingface_hub/en/guides/buckets)

## Extracted text segment 2

- Bucket sync uses both file size and modification time to compare files by default. [Primary source](https://huggingface.co/docs/huggingface_hub/en/guides/buckets)
- Files tracked with Xet are copied server-side using their hashes. [Primary source](https://huggingface.co/docs/huggingface_hub/en/guides/buckets)
