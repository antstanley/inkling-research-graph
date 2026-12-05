---
type: document
title: "AutoGPT Platform API | AutoGPT Platform | AutoGPT GitBook Assistant GitBook Assistant GitBook Assistant GitBook Assistant GitBook Assistant"
resource: https://agpt.co/docs/platform/api-and-integrations/api-guide
description: Findings from the retrieved public document.
source_sha256: 603b0e9093ee5387fc1baccad4a4d5f79d5b3414fb5aee449edd20404c4c1766
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- AutoGPT Cloud and self-hosted instances expose the same REST API, so an integration can switch between them by changing the base URL. [Primary source](https://agpt.co/docs/platform/api-and-integrations/api-guide)
- Agent runs are asynchronous. The API returns HTTP 202 and a run ID, which clients use to poll for the final status. [Primary source](https://agpt.co/docs/platform/api-and-integrations/api-guide)
