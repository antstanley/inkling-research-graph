---
type: document
title: "Question answering using embeddings-based search"
resource: https://developers.openai.com/cookbook/examples/question_answering_using_embeddings
description: Findings from the retrieved public document.
source_sha256: e335a55fdf25ce8de6e1af4d701114c28bbe4589f1a7c2b656a4ec22295367b0
reading_scope: Full extracted publisher body
reviewed_chunks: 4
---

## Extracted text segment 1

- The notebook demonstrates a question-answering workflow that retrieves relevant passages from a reference library and includes them with the question in a message to GPT. [Primary source](https://developers.openai.com/cookbook/examples/question_answering_using_embeddings)
- The workflow embeds each user question and uses the embeddings to rank document sections by relevance. [Primary source](https://developers.openai.com/cookbook/examples/question_answering_using_embeddings)

## Extracted text segment 2

- The notebook demonstrates how embeddings-based search can automate the selection of reference text for a question-answering prompt. [Primary source](https://developers.openai.com/cookbook/examples/question_answering_using_embeddings)
- The search function embeds the user’s query and ranks passages by cosine similarity to their stored embeddings. [Primary source](https://developers.openai.com/cookbook/examples/question_answering_using_embeddings)

## Extracted text segment 3

- The example ranks source passages by relevance to the query and adds them to GPT’s prompt until the next passage would exceed the token budget. [Primary source](https://developers.openai.com/cookbook/examples/question_answering_using_embeddings)
- The source reports that the highest-ranked passage listed medalists for all three curling events at the 2022 Winter Olympics. [Primary source](https://developers.openai.com/cookbook/examples/question_answering_using_embeddings)

## Extracted text segment 4

- The source reports that the tested GPT-4 models correctly named all 12 curling gold medalists at the 2022 Winter Olympics. [Primary source](https://developers.openai.com/cookbook/examples/question_answering_using_embeddings)
- The source says search-based question answering works best for straightforward lookups and struggles when an answer requires reasoning across several sources. [Primary source](https://developers.openai.com/cookbook/examples/question_answering_using_embeddings)
