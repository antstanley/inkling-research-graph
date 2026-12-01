---
type: document
title: "GitHub - Engelberg/instaparse · GitHub"
resource: https://github.com/Engelberg/instaparse
description: Findings from the retrieved public document.
source_sha256: 94b9a66a091b781dcfd1b3109040b07d965d9981674ce4c7c28cad9dbc12aab4
reading_scope: Full extracted publisher body
reviewed_chunks: 5
---

## Extracted text segment 1

- Instaparse converts EBNF or ABNF grammar specifications into parsers that return a parse tree for an input string. [Primary source](https://github.com/Engelberg/instaparse)
- Instaparse can return all parses of an input as a lazy sequence, which helps diagnose ambiguous grammars. [Primary source](https://github.com/Engelberg/instaparse)

## Extracted text segment 2

- Instaparse’s insta/parses function returns all valid parse trees as a lazy sequence, which can reveal ambiguity in a grammar. [Primary source](https://github.com/Engelberg/instaparse)
- Positive lookahead checks whether upcoming input matches an expression while leaving the input position unchanged. [Primary source](https://github.com/Engelberg/instaparse)

## Extracted text segment 3

- Instaparse’s slash operator keeps alternative parses available while moving the preferred parse to the front of the results. [Primary source](https://github.com/Engelberg/instaparse)
- Instaparse’s total parse mode completes the tree even when parsing fails and represents the failure point as a node. [Primary source](https://github.com/Engelberg/instaparse)

## Extracted text segment 4

- Instaparse adds line and column metadata to a parse tree in a second pass over the original input and the tree. [Primary source](https://github.com/Engelberg/instaparse)
- Instaparse optionally supports namespaced grammar non-terminals and emits their corresponding namespaced keywords as parse-tree tags. [Primary source](https://github.com/Engelberg/instaparse)

## Extracted text segment 5

- Instaparse uses case-sensitive string terminals by default in EBNF and case-insensitive terminals in ABNF. The string-ci option overrides either default across the grammar. [Primary source](https://github.com/Engelberg/instaparse)
- The Instaparse author reports that using an alternative hashing strategy in a wrapper for Clojure vectors reduced running time from quadratic to linear for many parsers. [Primary source](https://github.com/Engelberg/instaparse)
