---
type: document
title: "std::jthread - cppreference.com"
resource: https://cppreference.com/cpp/thread/jthread
description: Findings from the retrieved public document.
source_sha256: 4062ad69069cd1c20594e46c27462f93b6a16208d5debe3cbf4b79761d35ae2b
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- When a joinable std::jthread is destroyed, its destructor requests a stop and joins the thread. [Primary source](https://cppreference.com/cpp/thread/jthread)
- A callable started by std::jthread can receive a std::stop_token as its first argument and use it to check for stop requests. [Primary source](https://cppreference.com/cpp/thread/jthread)
