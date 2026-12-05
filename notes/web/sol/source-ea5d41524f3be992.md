---
type: document
title: "GitHub - FourierTransformer/lua-simdjson: simdjson bindings for lua · GitHub"
resource: https://github.com/FourierTransformer/lua-simdjson
description: Findings from the retrieved public document.
source_sha256: 526ed84fef9cdd6b81971ac9d3d95e92ea4ca2bc9aa262f6b71f6674ada1cd10
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- The lua-simdjson parse method returns a Lua table, while open keeps the data in simdjson’s internal format and lets callers retrieve values by JSON pointer. [Primary source](https://github.com/FourierTransformer/lua-simdjson)
- The author reports benchmarking lua-simdjson against lua-cjson, rapidjson, and dkjson by parsing each file from memory 100 times and averaging the time to produce a Lua table. [Primary source](https://github.com/FourierTransformer/lua-simdjson)
