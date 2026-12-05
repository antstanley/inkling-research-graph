---
type: document
title: "ObjectId() (mongosh method) - Database Manual - MongoDB Docs arrow-right arrow-right arrow-right arrow-right arrow-right arrow-right arrow-right arrow-right arrow-right menu-vertic"
resource: https://www.mongodb.com/docs/manual/reference/method/objectid/
description: Findings from the retrieved public document.
source_sha256: b30b0fa6559a8339243d41a0db012936c0fcafe62e9202cd61f3b04fa1afca7f
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- A MongoDB ObjectId contains a 4-byte creation timestamp, a 5-byte random value generated per client process, and a 3-byte incrementing counter. [Primary source](https://www.mongodb.com/docs/manual/reference/method/objectid/)
- In mongosh, ObjectId.getTimestamp() returns the timestamp embedded in an ObjectId as a Date. [Primary source](https://www.mongodb.com/docs/manual/reference/method/objectid/)
