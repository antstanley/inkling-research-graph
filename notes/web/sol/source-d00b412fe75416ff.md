---
type: document
title: "RFC 7230 - Hypertext Transfer Protocol (HTTP/1.1): Message Syntax and Routing"
resource: https://datatracker.ietf.org/doc/html/rfc7230
description: Findings from the retrieved public document.
source_sha256: 177cdc613f3699c755d6a24de2cbb37715aeb94a409bb7a0a2fff0ff201a092e
reading_scope: Full extracted publisher body
reviewed_chunks: 15
---

## Extracted text segment 1

- RFC 7230 specifies how HTTP messages are framed and forwarded. [Primary source](https://datatracker.ietf.org/doc/html/rfc7230)
- HTTP gives clients a uniform interface that hides how a service is implemented. [Primary source](https://datatracker.ietf.org/doc/html/rfc7230)

## Extracted text segment 2

- HTTP is stateless, so each request can be interpreted independently of earlier requests. [Primary source](https://datatracker.ietf.org/doc/html/rfc7230)
- An HTTP cache can answer an equivalent request with a stored response, shortening the chain of connections that the request and response traverse. [Primary source](https://datatracker.ietf.org/doc/html/rfc7230)

## Extracted text segment 3

- HTTP conformance requires an implementation to meet the requirements for every role it performs, including rules for protocol element syntax and meaning. [Primary source](https://datatracker.ietf.org/doc/html/rfc7230)
- The HTTP minor version advertises the sender’s highest supported minor version within the same major version. [Primary source](https://datatracker.ietf.org/doc/html/rfc7230)

## Extracted text segment 4

- RFC 7230 defines HTTPS authority using both TLS and TCP and sets 443 as the default port. [Primary source](https://datatracker.ietf.org/doc/html/rfc7230)
- RFC 7230 requires recipients to parse HTTP messages as bytes using an encoding that includes US-ASCII. [Primary source](https://datatracker.ietf.org/doc/html/rfc7230)

## Extracted text segment 5

- RFC 7230 specifies that HTTP messages use a generic header parser that extracts field values before interpreting their field-specific syntax. [Primary source](https://datatracker.ietf.org/doc/html/rfc7230)
- RFC 7230 requires servers to return an appropriate 4xx response when request headers exceed the size the server is willing to process. [Primary source](https://datatracker.ietf.org/doc/html/rfc7230)

## Extracted text segment 6

- RFC 7230 specifies that a valid Content-Length gives the expected message body length in octets when Transfer-Encoding is absent. [Primary source](https://datatracker.ietf.org/doc/html/rfc7230)
- RFC 7230 classifies a chunked message body as incomplete when the recipient has yet to receive the terminating zero-sized chunk. [Primary source](https://datatracker.ietf.org/doc/html/rfc7230)

## Extracted text segment 7

- HTTP/1.1 chunked transfer coding lets a sender stream a body of unknown total size by indicating the size of each chunk. [Primary source](https://datatracker.ietf.org/doc/html/rfc7230)
- A chunked message can carry metadata generated during transmission in trailer fields at the end of the message. [Primary source](https://datatracker.ietf.org/doc/html/rfc7230)

## Extracted text segment 8

- HTTP/1.1 defines four request-target formats. The request method and whether the request goes to a proxy determine which format applies. [Primary source](https://datatracker.ietf.org/doc/html/rfc7230)
- The Host header carries the target URI's host and port information so an origin server can serve multiple host names on one IP address. [Primary source](https://datatracker.ietf.org/doc/html/rfc7230)

## Extracted text segment 9

- Each HTTP intermediary appends its own entry to the Via header, recording the intermediaries in forwarding order. [Primary source](https://datatracker.ietf.org/doc/html/rfc7230)
- HTTP/1.1 uses persistent connections by default, allowing multiple requests and responses to share one connection. [Primary source](https://datatracker.ietf.org/doc/html/rfc7230)

## Extracted text segment 10

- RFC 7230 permits an HTTP/1.1 server to process pipelined requests in parallel when every request uses a safe method, and requires responses to follow the original request order. [Primary source](https://datatracker.ietf.org/doc/html/rfc7230)
- RFC 7230 describes the Upgrade header as a way to switch from HTTP/1.1 to a different protocol while keeping the existing connection. [Primary source](https://datatracker.ietf.org/doc/html/rfc7230)

## Extracted text segment 11

- RFC 7230 extends ABNF with a shorthand for comma-separated lists to make some HTTP header field definitions easier to read. [Primary source](https://datatracker.ietf.org/doc/html/rfc7230)
- The message/http media type can carry one HTTP request or response that meets MIME limits on line length and encoding. [Primary source](https://datatracker.ietf.org/doc/html/rfc7230)

## Extracted text segment 12

- RFC 7230 describes HTTPS as protecting against attacks on HTTP authority when TLS is secure and the client verifies the server identity against the target URI. [Primary source](https://datatracker.ietf.org/doc/html/rfc7230)
- HTTP uses explicit lengths or chunk boundaries to detect whether a message arrived in full. [Primary source](https://datatracker.ietf.org/doc/html/rfc7230)

## Extracted text segment 13

- HTTP/1.0 added request methods and MIME-like messaging that allowed messages to carry metadata. [Primary source](https://datatracker.ietf.org/doc/html/rfc7230)
- HTTP/1.1 requires the Host header in requests so servers can identify the intended host. [Primary source](https://datatracker.ietf.org/doc/html/rfc7230)

## Extracted text segment 14

- RFC 7230 requires transfer codings to be decoded before an HTTP message is forwarded over a MIME-compliant protocol. [Primary source](https://datatracker.ietf.org/doc/html/rfc7230)
- RFC 7230 requires recipients to treat invalid Content-Length header fields as errors. [Primary source](https://datatracker.ietf.org/doc/html/rfc7230)

## Extracted text segment 15

- The Datatracker lists RFC 7230 as a Proposed Standard published in June 2014. [Primary source](https://datatracker.ietf.org/doc/html/rfc7230)
- The Datatracker records RFC 9110 and RFC 9112 as obsoleting RFC 7230. [Primary source](https://datatracker.ietf.org/doc/html/rfc7230)
