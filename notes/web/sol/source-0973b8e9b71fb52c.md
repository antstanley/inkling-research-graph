---
type: document
title: "GitHub - WebAssembly/binaryen: Optimizer and compiler/toolchain library for WebAssembly · GitHub"
resource: https://github.com/WebAssembly/binaryen
description: Findings from the retrieved public document.
source_sha256: 8d933eec612a86085a4db641bf09eaf1bdf4cf2ef8fdf62403ee88b7d44b73a7
reading_scope: Full extracted publisher body
reviewed_chunks: 3
---

## Extracted text segment 1

- Binaryen can load a WebAssembly module, optimize it, and emit the result as WebAssembly in a single command. [Primary source](https://github.com/WebAssembly/binaryen)
- Binaryen uses a separate Stack IR for optimizations tailored to the stack-machine form of WebAssembly binaries. [Primary source](https://github.com/WebAssembly/binaryen)

## Extracted text segment 2

- Binaryen’s CoalesceLocals pass analyzes live ranges and reuses WebAssembly locals to reduce their number and remove copies between them. [Primary source](https://github.com/WebAssembly/binaryen)
- wasm-ctor-eval runs all or part of a function at compile time and saves the resulting state in the WebAssembly module so execution can resume from that point at runtime. [Primary source](https://github.com/WebAssembly/binaryen)

## Extracted text segment 3

- wasm-merge connects WebAssembly module imports to exports at compile time, reducing the JavaScript needed to link modules at runtime. [Primary source](https://github.com/WebAssembly/binaryen)
- Binaryen maps source maps and WebAssembly text annotations to the same internal representation for debug locations. [Primary source](https://github.com/WebAssembly/binaryen)
