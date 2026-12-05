---
type: document
title: "Grading rubrics - Docs by LangChain"
resource: https://docs.langchain.com/oss/python/deepagents/rubric
description: Findings from the retrieved public document.
source_sha256: 07c0e051569f1445f4e8422163109937719227c78b3a234343be8b339d78942f
reading_scope: Full extracted publisher body
reviewed_chunks: 3
---

## Extracted text segment 1

- RubricMiddleware uses a dedicated model to evaluate the agent’s transcript against a rubric at runtime. [Primary source](https://docs.langchain.com/oss/python/deepagents/rubric)
- When the grader requests revisions, the middleware adds feedback for each criterion to the conversation and reruns the agent. [Primary source](https://docs.langchain.com/oss/python/deepagents/rubric)

## Extracted text segment 2

- RubricMiddleware passes a RubricEvaluation dictionary to the callback after every grading pass. [Primary source](https://docs.langchain.com/oss/python/deepagents/rubric)
- The example gives the grader a test suite to check the behavior of the generated duplicate-finding function before reaching a verdict. [Primary source](https://docs.langchain.com/oss/python/deepagents/rubric)

## Extracted text segment 3

- The rubric gives the grader a checklist of criteria to apply to the agent’s output. [Primary source](https://docs.langchain.com/oss/python/deepagents/rubric)
- When the grader identifies issues, the agent uses the feedback to revise its implementation and submits it for another review. [Primary source](https://docs.langchain.com/oss/python/deepagents/rubric)
