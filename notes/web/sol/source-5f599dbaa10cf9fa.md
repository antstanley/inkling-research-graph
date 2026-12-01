---
type: document
title: "GitHub - GiovanniPasq/agentic-rag-for-dummies: A modular Agentic RAG built with LangGraph — learn Retrieval-Augmented Generation Agents in minutes. · GitHub"
resource: https://github.com/GiovanniPasq/agentic-rag-for-dummies
description: Findings from the retrieved public document.
source_sha256: 9d1069cd1ad36b60704e13a55cad652547caaad28264f48b1a18f93ed0e4fb11
reading_scope: Full extracted publisher body
reviewed_chunks: 5
---

## Extracted text segment 1

- The retrieval workflow searches small child chunks and fetches their larger parent chunks to provide context for answer generation. [Primary source](https://github.com/GiovanniPasq/agentic-rag-for-dummies)
- The companion evaluation notebook applies RAGAS metrics to final answers and to the child and parent chunk outputs used by the agent. [Primary source](https://github.com/GiovanniPasq/agentic-rag-for-dummies)

## Extracted text segment 2

- Child-chunk search returns short document excerpts with filenames and parent IDs, which link each result to a larger passage. [Primary source](https://github.com/GiovanniPasq/agentic-rag-for-dummies)
- The query-rewriting prompt caps the output at three questions and reserves splitting for distinct information needs. [Primary source](https://github.com/GiovanniPasq/agentic-rag-for-dummies)

## Extracted text segment 3

- The agent configuration caps each research run at eight tool calls and ten iterations. [Primary source](https://github.com/GiovanniPasq/agentic-rag-for-dummies)
- The workflow gives the language model the original question and the agents’ answers in question order to synthesize a final response. [Primary source](https://github.com/GiovanniPasq/agentic-rag-for-dummies)

## Extracted text segment 4

- The LangGraph workflow uses the Send API to run an independent agent subgraph for each sub-question in parallel. [Primary source](https://github.com/GiovanniPasq/agentic-rag-for-dummies)
- When the agent's context exceeds the token threshold, the workflow compresses it and returns control to the orchestrator. [Primary source](https://github.com/GiovanniPasq/agentic-rag-for-dummies)

## Extracted text segment 5

- The troubleshooting guide recommends making document retrieval explicit in the system prompt when the model answers without consulting documents. [Primary source](https://github.com/GiovanniPasq/agentic-rag-for-dummies)
- The guide recommends increasing chunk size and parent size when retrieved passages lack context and answers feel fragmented. [Primary source](https://github.com/GiovanniPasq/agentic-rag-for-dummies)
