---
type: document
title: "web.archive.org"
resource: https://web.archive.org/web/20220408125855/http://upnp.org/resources/draft-leach-uuids-guids-00.txt
description: Findings from the retrieved public document.
source_sha256: c4f7ef107beb96a79e547adc0d85313f0f44055d222bdd560de79cc61954aeb7
reading_scope: Full extracted publisher body
reviewed_chunks: 3
---

## Extracted text segment 1

- The draft specifies a 16-octet record for UUIDs, which it also calls GUIDs. [Primary source](https://web.archive.org/web/20220408125855/http://upnp.org/resources/draft-leach-uuids-guids-00.txt)
- The draft changes the clock sequence when the local clock moves backward or the last saved UTC value is lost, reducing the risk of duplicate UUIDs. [Primary source](https://web.archive.org/web/20220408125855/http://upnp.org/resources/draft-leach-uuids-guids-00.txt)

## Extracted text segment 2

- The draft specifies that single dashes separate selected fields in the human-readable UUID format. [Primary source](https://web.archive.org/web/20220408125855/http://upnp.org/resources/draft-leach-uuids-guids-00.txt)
- The draft treats UUID fields as unsigned integers and compares corresponding fields in order of significance. [Primary source](https://web.archive.org/web/20220408125855/http://upnp.org/resources/draft-leach-uuids-guids-00.txt)

## Extracted text segment 3

- The UUID implementation seeds its pseudorandom generator by folding the current system time with XOR and adding the process ID. [Primary source](https://web.archive.org/web/20220408125855/http://upnp.org/resources/draft-leach-uuids-guids-00.txt)
- When the system clock moves backward, the UUID generator advances its clock sequence and resets the timestamp adjustment to zero. [Primary source](https://web.archive.org/web/20220408125855/http://upnp.org/resources/draft-leach-uuids-guids-00.txt)
