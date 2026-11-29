---
type: document
title: "PostgreSQL: Documentation: 9.6: pgcrypto"
resource: http://web.archive.org/web/20170928102924/https://www.postgresql.org/docs/9.6/static/pgcrypto.html
description: Findings from the retrieved public document.
source_sha256: b9124f18d2fa6f5f865225877ec5e5a0a6d0f716101b33e570b6a8e43b5d9865
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- PostgreSQL's pgcrypto module supports both symmetric-key and public-key encryption under OpenPGP. [Primary source](http://web.archive.org/web/20170928102924/https://www.postgresql.org/docs/9.6/static/pgcrypto.html)
- The pgcrypto hmac function requires the key to recompute the message authentication code. [Primary source](http://web.archive.org/web/20170928102924/https://www.postgresql.org/docs/9.6/static/pgcrypto.html)

## Extracted text segment 2

- The documentation states that gen_random_bytes returns cryptographically strong random bytes and caps each call at 1,024 bytes. [Primary source](http://web.archive.org/web/20170928102924/https://www.postgresql.org/docs/9.6/static/pgcrypto.html)
- Building pgcrypto with zlib enables its PGP encryption functions to compress data before encryption. [Primary source](http://web.archive.org/web/20170928102924/https://www.postgresql.org/docs/9.6/static/pgcrypto.html)
