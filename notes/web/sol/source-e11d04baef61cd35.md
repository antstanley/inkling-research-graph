---
type: document
title: "RFC 7231 - Hypertext Transfer Protocol (HTTP/1.1): Semantics and Content"
resource: https://httpwg.org/specs/rfc7231.html
description: Findings from the retrieved public document.
source_sha256: 07684d24dcf2d58c48c26524c75fe2abd4d799cd397aca334268542009f550be
reading_scope: Full extracted publisher body
reviewed_chunks: 15
---

## Extracted text segment 1

- RFC 7231 defines what HTTP/1.1 requests and responses mean. [Primary source](https://httpwg.org/specs/rfc7231.html)
- An HTTP representation can describe a resource's past, current, or desired state. [Primary source](https://httpwg.org/specs/rfc7231.html)

## Extracted text segment 2

- HTTP senders must list content codings in the Content-Encoding header in the order they applied them. [Primary source](https://httpwg.org/specs/rfc7231.html)
- The HTTP Content-Language header identifies the natural languages of the audience for which a representation is intended. [Primary source](https://httpwg.org/specs/rfc7231.html)

## Extracted text segment 3

- An HTTP request's method determines the purpose of its payload. [Primary source](https://httpwg.org/specs/rfc7231.html)
- In reactive negotiation, the server lists available representations and the user agent chooses among them. [Primary source](https://httpwg.org/specs/rfc7231.html)

## Extracted text segment 4

- The HTTP specification requires general-purpose servers to support both GET and HEAD. [Primary source](https://httpwg.org/specs/rfc7231.html)
- The HTTP specification defines idempotence by whether repeating an identical request has the same intended effect on the server as sending it once. [Primary source](https://httpwg.org/specs/rfc7231.html)

## Extracted text segment 5

- An HTTP PUT request supplies a representation intended to replace the target resource's state. [Primary source](https://httpwg.org/specs/rfc7231.html)
- An HTTP OPTIONS request asks the origin server or an intermediary which communication options are available for a target resource. [Primary source](https://httpwg.org/specs/rfc7231.html)

## Extracted text segment 6

- HTTP clients use TRACE to see what the final recipient received for testing and diagnostics. [Primary source](https://httpwg.org/specs/rfc7231.html)
- The HTTP Accept header lets clients identify which media types they can accept in a response. [Primary source](https://httpwg.org/specs/rfc7231.html)

## Extracted text segment 7

- When multiple media ranges in the Accept header match a media type, the most specific match takes precedence. [Primary source](https://httpwg.org/specs/rfc7231.html)
- When several response content codings are acceptable, Accept-Encoding gives preference to the coding with the highest nonzero quality value. [Primary source](https://httpwg.org/specs/rfc7231.html)

## Extracted text segment 8

- The User-Agent header identifies the software that sent the request and its significant subproducts. [Primary source](https://httpwg.org/specs/rfc7231.html)
- The first digit of an HTTP status code identifies the response class. [Primary source](https://httpwg.org/specs/rfc7231.html)

## Extracted text segment 9

- HTTP 205 signals that the server fulfilled the request and wants the client to restore the document view to its original state. [Primary source](https://httpwg.org/specs/rfc7231.html)
- HTTP 300 indicates that the target resource has multiple representations and lets the user or user agent choose a preferred one. [Primary source](https://httpwg.org/specs/rfc7231.html)

## Extracted text segment 10

- HTTP 409 indicates that a conflict with the target resource’s current state prevented the server from completing the request. [Primary source](https://httpwg.org/specs/rfc7231.html)
- The HTTP specification requires recipients to accept all three HTTP-date formats when parsing timestamps in HTTP headers. [Primary source](https://httpwg.org/specs/rfc7231.html)

## Extracted text segment 11

- The HTTP Date header records when the message originated. [Primary source](https://httpwg.org/specs/rfc7231.html)
- In an HTTP 201 Created response, the Location header identifies the primary resource created by the request. [Primary source](https://httpwg.org/specs/rfc7231.html)

## Extracted text segment 12

- Adding a value to the HTTP status code registry requires IETF review. [Primary source](https://httpwg.org/specs/rfc7231.html)
- A new HTTP status code can require a zero-length response payload. [Primary source](https://httpwg.org/specs/rfc7231.html)

## Extracted text segment 13

- The source recommends submitting sensitive form data via POST because GET places it in the request target, where it may be logged or displayed. [Primary source](https://httpwg.org/specs/rfc7231.html)
- The source explains that browser fingerprinting can recognize a user agent over time through a combination of its distinctive characteristics. [Primary source](https://httpwg.org/specs/rfc7231.html)

## Extracted text segment 14

- HTTP/1.1 limits the date formats it uses to make dates easier to compare. [Primary source](https://httpwg.org/specs/rfc7231.html)
- HTTP accepts CRLF, a bare carriage return, or a bare line feed as a line break in text content. [Primary source](https://httpwg.org/specs/rfc7231.html)

## Extracted text segment 15

- The HTTP grammar recognizes the RFC 850 and asctime formats as obsolete date formats. [Primary source](https://httpwg.org/specs/rfc7231.html)
- The HTTP grammar defines the time of day as hours, minutes, and seconds separated by colons. [Primary source](https://httpwg.org/specs/rfc7231.html)
