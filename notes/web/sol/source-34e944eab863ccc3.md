---
type: document
title: "draft-ietf-httpbis-layered-cookies-02"
resource: https://datatracker.ietf.org/doc/html/draft-ietf-httpbis-layered-cookies
description: Findings from the retrieved public document.
source_sha256: 86f630b37ec7983dd4de72889345c6471de3e396e40841b2b99b45b5617563df
reading_scope: Full extracted publisher body
reviewed_chunks: 6
---

## Extracted text segment 1

- The draft defines the Cookie and Set-Cookie HTTP header fields, which let servers keep session state in user agents. [Primary source](https://datatracker.ietf.org/doc/html/draft-ietf-httpbis-layered-cookies)
- The draft gives cookie consumers more lenient requirements so they can accept some cookies that producers are advised against creating. [Primary source](https://datatracker.ietf.org/doc/html/draft-ietf-httpbis-layered-cookies)

## Extracted text segment 2

- User agents include applicable, unexpired cookies in the Cookie header of outgoing HTTP requests. [Primary source](https://datatracker.ietf.org/doc/html/draft-ietf-httpbis-layered-cookies)
- When a cookie specifies both Max-Age and Expires, Max-Age determines its expiration. [Primary source](https://datatracker.ietf.org/doc/html/draft-ietf-httpbis-layered-cookies)

## Extracted text segment 3

- The specification requires servers to accept multiple Cookie header fields in a single request. [Primary source](https://datatracker.ietf.org/doc/html/draft-ietf-httpbis-layered-cookies)
- When the cookie store exceeds its global limit, the user agent evicts the least recently accessed cookies first. [Primary source](https://datatracker.ietf.org/doc/html/draft-ietf-httpbis-layered-cookies)

## Extracted text segment 4

- The cookie parser trims leading and trailing whitespace bytes from the cookie name and value. [Primary source](https://datatracker.ietf.org/doc/html/draft-ietf-httpbis-layered-cookies)
- Cookie retrieval orders cookies by descending path length, with earlier creation times first when path lengths are equal. [Primary source](https://datatracker.ietf.org/doc/html/draft-ietf-httpbis-layered-cookies)

## Extracted text segment 5

- The specification recommends that servers handle missing cookies gracefully because user agents can evict them at any time. [Primary source](https://datatracker.ietf.org/doc/html/draft-ietf-httpbis-layered-cookies)
- The specification describes how some user agents isolate cookies by first-party context, so the site being browsed determines which cookies are sent. [Primary source](https://datatracker.ietf.org/doc/html/draft-ietf-httpbis-layered-cookies)

## Extracted text segment 6

- A server can use the session identifier in a cookie as a key to retrieve the associated server-side session state. [Primary source](https://datatracker.ietf.org/doc/html/draft-ietf-httpbis-layered-cookies)
- The draft describes strict-mode SameSite cookies as a defense against cross-site request forgery when the client supports them and recommends pairing them with server-side protections. [Primary source](https://datatracker.ietf.org/doc/html/draft-ietf-httpbis-layered-cookies)
