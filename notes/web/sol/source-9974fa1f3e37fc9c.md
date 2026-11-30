---
type: document
title: "regex_automata - Rust"
resource: https://docs.rs/regex-automata/latest/regex_automata/
description: Findings from the retrieved public document.
source_sha256: f8876fa6c0048679d82a1bd3a65257837a4f473b2cbde0ea46fb984e2b8b6b71
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- The crate primarily supplies the regex crate's internal engines and also exposes those engines for direct use. [Primary source](https://docs.rs/regex-automata/latest/regex_automata/)
- The documentation guarantees worst-case O(m * n) search time, where m is the regex length and n is the haystack length. [Primary source](https://docs.rs/regex-automata/latest/regex_automata/)

## Extracted text segment 2

- The meta regex engine can switch to another engine when a configured search failure occurs. [Primary source](https://docs.rs/regex-automata/latest/regex_automata/)
- The dfa-search feature supports regex searches in embedded or freestanding environments by loading a previously serialized DFA. [Primary source](https://docs.rs/regex-automata/latest/regex_automata/)
