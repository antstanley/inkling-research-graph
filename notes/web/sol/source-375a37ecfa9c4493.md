---
type: document
title: "Parsing JSON is a Minefield"
resource: https://seriot.ch/security/parsing_json.html
description: Findings from the retrieved public document.
source_sha256: 1d0935071674716e7c09b97ee28e14bdb1eb3cf76cfb82514d3342a71959242d
reading_scope: Full extracted publisher body
reviewed_chunks: 4
---

## Extracted text segment 1

- The author reports that every JSON parser tested behaved differently from the others on the test corpus. [Primary source](https://seriot.ch/security/parsing_json.html)
- The article explains that RFC 8259 recommends unique names within each JSON object. [Primary source](https://seriot.ch/security/parsing_json.html)

## Extracted text segment 2

- The test harness uses a Python script to run every JSON parser against each test file. [Primary source](https://seriot.ch/security/parsing_json.html)
- The source reports that some JSON parsers substitute replacement characters for invalid escaped code points. [Primary source](https://seriot.ch/security/parsing_json.html)

## Extracted text segment 3

- Freddy represents JSON node types with a Swift enum. [Primary source](https://seriot.ch/security/parsing_json.html)
- The author used log output and debuggers to observe how different parsers represented the same JSON inputs. [Primary source](https://seriot.ch/security/parsing_json.html)

## Extracted text segment 4

- The author built STJSON in Swift 3 to explore JSON parsing edge cases and try to pass the full test suite. [Primary source](https://seriot.ch/security/parsing_json.html)
- The author reports that among more than 30 JSON parsers tested, every parser handled the document set differently from every other parser. [Primary source](https://seriot.ch/security/parsing_json.html)
