---
type: document
title: "The default String deserializer does not enforce coercion configs · Issue #3240 · FasterXML/jackson-databind · GitHub"
resource: https://github.com/FasterXML/jackson-databind/issues/3240
description: Findings from the retrieved public document.
source_sha256: 34defc5a936a95fe43169fd0621341924968ac2ad2e7cd5366960374b8d4421d
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- The report shows Jackson's default String deserializer accepting boolean, integer, and floating-point inputs despite coercion settings that require rejection. [Primary source](https://github.com/FasterXML/jackson-databind/issues/3240)
- In the reported test, a strict String deserializer rejected an integer in a list of strings with an error identifying the unexpected token and the expected string token. [Primary source](https://github.com/FasterXML/jackson-databind/issues/3240)
