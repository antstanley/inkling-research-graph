---
type: document
title: "TensorRT-LLM/docs/source/blogs/tech_blog/blog23_Joint_Optimization_of_Agent_Applications_and_TensorRT-LLM.md at main · NVIDIA/TensorRT-LLM · GitHub"
resource: https://github.com/NVIDIA/TensorRT-LLM/blob/main/docs/source/blogs/tech_blog/blog23_Joint_Optimization_of_Agent_Applications_and_TensorRT-LLM.md
description: Findings from the retrieved public document.
source_sha256: 579ad37696f6ba05d297b10c3048b4b56eb34145c1466474b02b455efbb00f1e
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- Scaffolding adds information about agent behavior to generation requests so the inference engine can use it when scheduling requests and managing the KV cache. [Primary source](https://github.com/NVIDIA/TensorRT-LLM/blob/main/docs/source/blogs/tech_blog/blog23_Joint_Optimization_of_Agent_Applications_and_TensorRT-LLM.md)
- The source reports that explicitly releasing KV cache blocks unlikely to be reused increased cache hit rates and reduced time to first token for chatbot requests. [Primary source](https://github.com/NVIDIA/TensorRT-LLM/blob/main/docs/source/blogs/tech_blog/blog23_Joint_Optimization_of_Agent_Applications_and_TensorRT-LLM.md)

## Extracted text segment 2

- Scaffolding records each request’s path through the agent application’s hierarchy so TensorRT-LLM can use it to reorder requests for batching. [Primary source](https://github.com/NVIDIA/TensorRT-LLM/blob/main/docs/source/blogs/tech_blog/blog23_Joint_Optimization_of_Agent_Applications_and_TensorRT-LLM.md)
- The authors report that agent-tree scheduling reduced average chat-task queuing delay from 18.3 seconds to 1.3 seconds during a burst of agent jobs. [Primary source](https://github.com/NVIDIA/TensorRT-LLM/blob/main/docs/source/blogs/tech_blog/blog23_Joint_Optimization_of_Agent_Applications_and_TensorRT-LLM.md)
