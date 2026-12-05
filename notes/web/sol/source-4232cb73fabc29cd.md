---
type: document
title: "Fetch Standard"
resource: https://fetch.spec.whatwg.org/
description: Findings from the retrieved public document.
source_sha256: 996127d03f335aa00e1e692e121ea01c5d3e20b66a3b9075d909ef3cbbb7c3ed
reading_scope: Full extracted publisher body
reviewed_chunks: 19
---

## Extracted text segment 1

- The Fetch Standard aims to give web platform APIs a common approach to retrieving resources. [Primary source](https://fetch.spec.whatwg.org/)
- Fetch represents HTTP headers as an ordered list of name-value pairs that can contain repeated names. [Primary source](https://fetch.spec.whatwg.org/)

## Extracted text segment 2

- Appending a header reuses the name casing of the first matching header already in the list. [Primary source](https://fetch.spec.whatwg.org/)
- The XMLHttpRequest API and the WebSocket handshake use the header combination operation. [Primary source](https://fetch.spec.whatwg.org/)

## Extracted text segment 3

- Fetch classifies status codes from 200 through 299 inclusive as ok statuses. [Primary source](https://fetch.spec.whatwg.org/)
- Fetch clones a body by splitting its stream into two branches, one for the original and one for the clone. [Primary source](https://fetch.spec.whatwg.org/)

## Extracted text segment 4

- In default cache mode, Fetch returns a fresh HTTP cache entry that matches the request. [Primary source](https://fetch.spec.whatwg.org/)
- Manual redirect mode gives a service worker an opaque-redirect filtered response so it can replay the redirect offline. [Primary source](https://fetch.spec.whatwg.org/)

## Extracted text segment 5

- Fetch can return a response before all of its fields are available. [Primary source](https://fetch.spec.whatwg.org/)
- A CORS filtered response uses the CORS-exposed header-name list to decide which headers to expose. [Primary source](https://fetch.spec.whatwg.org/)

## Extracted text segment 6

- A user agent keeps its pooled connections in an ordered set that can be empty. [Primary source](https://fetch.spec.whatwg.org/)
- The request’s network partition key determines which HTTP cache it uses when the key is present. [Primary source](https://fetch.spec.whatwg.org/)

## Extracted text segment 7

- The Fetch specification processes each Set-Cookie response header separately. [Primary source](https://fetch.spec.whatwg.org/)
- CORS lets servers opt in to sharing HTTP responses with other origins to reduce the risk of exposing data behind a firewall. [Primary source](https://fetch.spec.whatwg.org/)

## Extracted text segment 8

- The source describes X-Content-Type-Options as a way to require browsers to check a response's Content-Type against the request destination. [Primary source](https://fetch.spec.whatwg.org/)
- The source defines prefetch as the sole Sec-Purpose token and says it signals that the requested resource is expected to be needed soon. [Primary source](https://fetch.spec.whatwg.org/)

## Extracted text segment 9

- The Fetch algorithm accepts optional callbacks that run at different stages of a request. [Primary source](https://fetch.spec.whatwg.org/)
- Main fetch sets the response to a network error when Content Security Policy blocks the request. [Primary source](https://fetch.spec.whatwg.org/)

## Extracted text segment 10

- Fetch response handover uses an identity transform stream to detect when the response body stream ends. [Primary source](https://fetch.spec.whatwg.org/)
- The fetch override hook lets a user agent supply a response directly or return null to let the request proceed. [Primary source](https://fetch.spec.whatwg.org/)

## Extracted text segment 11

- The Fetch specification uses a cache to reduce the number of CORS preflight requests. [Primary source](https://fetch.spec.whatwg.org/)
- The Fetch specification returns a network error when the request’s redirect count reaches 20. [Primary source](https://fetch.spec.whatwg.org/)

## Extracted text segment 12

- Under stale-while-revalidate, Fetch serves the cached response to the current request and revalidates it in parallel. [Primary source](https://fetch.spec.whatwg.org/)
- The Fetch specification allows a user agent to buffer up to 64 kibibytes of a request body that cannot be recreated. [Primary source](https://fetch.spec.whatwg.org/)

## Extracted text segment 13

- A successful CORS preflight populates the browser's cache to reduce repeated preflight requests. [Primary source](https://fetch.spec.whatwg.org/)
- The browser must remove a CORS preflight cache entry when its max-age expires. [Primary source](https://fetch.spec.whatwg.org/)

## Extracted text segment 14

- Deferred fetching lets callers schedule a request to run when its fetch group terminates or after a timeout. [Primary source](https://fetch.spec.whatwg.org/)
- The specification allocates 640 kibibytes of deferred-fetch quota to each top-level traversable, such as a browser tab. [Primary source](https://fetch.spec.whatwg.org/)

## Extracted text segment 15

- The Fetch API supports reading a response body incrementally as data arrives. [Primary source](https://fetch.spec.whatwg.org/)
- Headers.get() joins values from headers with the same name into a single string using a comma and a space. [Primary source](https://fetch.spec.whatwg.org/)

## Extracted text segment 16

- The bytes() method consumes the body and returns its bytes as a Uint8Array. [Primary source](https://fetch.spec.whatwg.org/)
- Fetch requests follow redirects by default. [Primary source](https://fetch.spec.whatwg.org/)

## Extracted text segment 17

- Response.json creates a Response whose body contains the supplied data encoded as JSON. [Primary source](https://fetch.spec.whatwg.org/)
- The Request constructor creates a dependent abort signal from the supplied signal when one is provided. [Primary source](https://fetch.spec.whatwg.org/)

## Extracted text segment 18

- The Fetch specification allows fetchLater to queue a request for dispatch when the document terminates. [Primary source](https://fetch.spec.whatwg.org/)
- The Fetch specification rejects the fetch promise with a TypeError when the response is a network error. [Primary source](https://fetch.spec.whatwg.org/)

## Extracted text segment 19

- Fetch can automatically report to Resource Timing after the response has fully downloaded when the request specifies an initiator type. [Primary source](https://fetch.spec.whatwg.org/)
- The processResponse callback receives the response after its headers arrive, allowing the caller to read the body as a stream. [Primary source](https://fetch.spec.whatwg.org/)
