---
type: document
title: "Running the WebGPU CTS with the standalone runner"
resource: https://dawn.googlesource.com/dawn/+/HEAD/docs/standalone_cts_runner.md
description: Findings from the retrieved public document.
source_sha256: dc168b049fee0326c7a76d753cac18ae970ed3a05a6447b6ec1bcd9ff25126f8
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- Dawn’s standalone runner statically links V8 and Dawn into one executable so it can run the WebGPU conformance test suite without a Node.js installation. [Primary source](https://dawn.googlesource.com/dawn/+/HEAD/docs/standalone_cts_runner.md)
- When a test crashes or hangs, run-cts marks that test case as failed and continues with the next case. [Primary source](https://dawn.googlesource.com/dawn/+/HEAD/docs/standalone_cts_runner.md)
