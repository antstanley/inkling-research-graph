---
type: document
title: "MCP endpoint in Agent Server - Docs by LangChain"
resource: https://docs.langchain.com/langsmith/server-mcp
description: Findings from the retrieved public document.
source_sha256: 4ff9c211cfa5a55202a97162c8899889bc926b7023914a21258b502460faf366
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- Agent Server uses Streamable HTTP to expose LangGraph agents as tools for compatible MCP clients. [Primary source](https://docs.langchain.com/langsmith/server-mcp)
- When an MCP tool call pauses for input, Agent Server retains its state across requests and links it through requestState. [Primary source](https://docs.langchain.com/langsmith/server-mcp)
