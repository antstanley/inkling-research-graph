---
type: document
title: "Building RAG-based LLM Applications for Production"
resource: https://www.anyscale.com/blog/a-comprehensive-guide-for-building-rag-based-llm-applications-part-1
description: Findings from the retrieved public document.
source_sha256: 80dc6c2468f3bab39d07105786be6268910c8d732963d58d303297fc1764fb62
reading_scope: Full extracted publisher body
reviewed_chunks: 7
---

## Extracted text segment 1

- The guide builds a retrieval-augmented assistant to answer questions about Ray. [Primary source](https://www.anyscale.com/blog/a-comprehensive-guide-for-building-rag-based-llm-applications-part-1)
- The retrieval pipeline embeds document chunks and queries with the same model, then ranks chunks by their distance from the query embedding. [Primary source](https://www.anyscale.com/blog/a-comprehensive-guide-for-building-rag-based-llm-applications-part-1)

## Extracted text segment 2

- The retrieval pipeline embeds incoming queries with the same model used to embed the indexed text chunks. [Primary source](https://www.anyscale.com/blog/a-comprehensive-guide-for-building-rag-based-llm-applications-part-1)
- The evaluation design tests retrieval and answer generation separately and also assesses response quality across the full pipeline. [Primary source](https://www.anyscale.com/blog/a-comprehensive-guide-for-building-rag-based-llm-applications-part-1)

## Extracted text segment 3

- To bootstrap an evaluation dataset, the source proposes using an LLM to generate questions that individual text chunks can answer. [Primary source](https://www.anyscale.com/blog/a-comprehensive-guide-for-building-rag-based-llm-applications-part-1)
- The source reports higher answer quality when the model received five retrieved chunks than when it received no context. [Primary source](https://www.anyscale.com/blog/a-comprehensive-guide-for-building-rag-based-llm-applications-part-1)

## Extracted text segment 4

- The fine-tuning workflow generates one synthetic question per dataset section and trains the embedding model to match queries to their source sections. [Primary source](https://www.anyscale.com/blog/a-comprehensive-guide-for-building-rag-based-llm-applications-part-1)
- The source reports that embedding-layer fine-tuning achieved a test retrieval score of approximately 0.7345 and a quality score of approximately 3.5819. [Primary source](https://www.anyscale.com/blog/a-comprehensive-guide-for-building-rag-based-llm-applications-part-1)

## Extracted text segment 5

- The retrieval workflow combines vector search with lexical search, which matches exact tokens in queries and document chunks. [Primary source](https://www.anyscale.com/blog/a-comprehensive-guide-for-building-rag-based-llm-applications-part-1)
- The reranker predicts which documentation section best matches the query and moves retrieved chunks from that section to the top. [Primary source](https://www.anyscale.com/blog/a-comprehensive-guide-for-building-rag-based-llm-applications-part-1)

## Extracted text segment 6

- The reranker promotes retrieved sources with the predicted tag when the prediction exceeds the confidence threshold. [Primary source](https://www.anyscale.com/blog/a-comprehensive-guide-for-building-rag-based-llm-applications-part-1)
- A supervised classifier chooses whether an open-source model or GPT-4 answers each query. [Primary source](https://www.anyscale.com/blog/a-comprehensive-guide-for-building-rag-based-llm-applications-part-1)

## Extracted text segment 7

- The authors report that reviewing low-scoring queries often revealed gaps in the Ray documentation. [Primary source](https://www.anyscale.com/blog/a-comprehensive-guide-for-building-rag-based-llm-applications-part-1)
- Anyscale Doctor calls the Ray documentation LLM to help developers diagnose and resolve Ray-related issues. [Primary source](https://www.anyscale.com/blog/a-comprehensive-guide-for-building-rag-based-llm-applications-part-1)
