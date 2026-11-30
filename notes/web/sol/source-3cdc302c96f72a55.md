---
type: document
title: "Finding Bugs in TensorFlow with LibFuzzer"
resource: https://da-data.blogspot.com/2017/01/finding-bugs-in-tensorflow-with.html
description: Findings from the retrieved public document.
source_sha256: ac3ead5a35c996ee09f6366a681ab7d2faf3591be69f76a21a96e84e9848bc7e
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- The author focused TensorFlow fuzz testing on finding crashes, starting with image decoders because example inputs were readily available. [Primary source](https://da-data.blogspot.com/2017/01/finding-bugs-in-tensorflow-with.html)
- The author reports that fuzzing uncovered TensorFlow error paths that terminated the process instead of returning an error to the caller. [Primary source](https://da-data.blogspot.com/2017/01/finding-bugs-in-tensorflow-with.html)
