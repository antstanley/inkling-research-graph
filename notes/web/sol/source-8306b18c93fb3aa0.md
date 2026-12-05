---
type: document
title: "How Long Can Open-Source LLMs Truly Promise on Context Length? - LMSYS Org"
resource: https://www.lmsys.org/blog/2023-06-29-longchat
description: Findings from the retrieved public document.
source_sha256: 9c21e4ee3176faa3078409164d3276d8ddbdad61ec6f011ec96e434854e412bf
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- LongChat scales token position indices by dividing them by eight before applying rotary position embeddings for a 16,384-token context. [Primary source](https://www.lmsys.org/blog/2023-06-29-longchat)
- The LongChat team reported that LongChat-13B-16K lost accuracy on fine-grained line retrieval as the context length approached 16,000 tokens. [Primary source](https://www.lmsys.org/blog/2023-06-29-longchat)

## Extracted text segment 2

- The authors report a gap between generating coherent text and retrieving information or reasoning over long contexts. [Primary source](https://www.lmsys.org/blog/2023-06-29-longchat)
- The authors observed memory and throughput issues during both training and inference with chatbots using longer contexts. [Primary source](https://www.lmsys.org/blog/2023-06-29-longchat)
