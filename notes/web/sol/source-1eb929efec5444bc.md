---
type: document
title: "GitHub - ExtReMLapin/fast_brainfuck.lua: High performance brainfuck transpiler/interpreter for Lua with FFI support. Very fast implementation with multiple optimization passes. · G"
resource: https://github.com/ExtReMLapin/fast_brainfuck.lua
description: Findings from the retrieved public document.
source_sha256: fb7c20f65b9f24ab7b561d662c9f6d1ce6f3b097ed6b7c553656ed0b0b28a772
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- The transpiler converts Brainfuck into an intermediate representation and runs multiple optimization passes before generating Lua. [Primary source](https://github.com/ExtReMLapin/fast_brainfuck.lua)
- The source reports a runtime of 0.171875 seconds for hanoi.bf with the dynamic assignment folding pass enabled on a Ryzen 3700X under WSL. [Primary source](https://github.com/ExtReMLapin/fast_brainfuck.lua)
