---
type: document
title: "RFC 2616 - Hypertext Transfer Protocol -- HTTP/1.1"
resource: https://datatracker.ietf.org/doc/rfc2616/
description: Findings from the retrieved public document.
source_sha256: e5f5f461fef549d3640dda3f2db4b6c235e61c2aba5eb59a5fb41bafca9fd448
reading_scope: Full extracted publisher body
reviewed_chunks: 29
---

## Extracted text segment 1

- RFC 2616 defines HTTP/1.1 and updates the earlier specification in RFC 2068. [Primary source](https://datatracker.ietf.org/doc/rfc2616/)
- HTTP supports identifying and negotiating data representations so systems can be designed independently of the data they exchange. [Primary source](https://datatracker.ietf.org/doc/rfc2616/)

## Extracted text segment 2

- RFC 2616 describes HTTP as an application-level protocol for distributed, collaborative hypermedia systems. [Primary source](https://datatracker.ietf.org/doc/rfc2616/)
- HTTP supports an extensible set of methods and headers that express the purpose of a request. [Primary source](https://datatracker.ietf.org/doc/rfc2616/)

## Extracted text segment 3

- RFC 2616 allows multiple request and response exchanges over a single HTTP/1.1 connection. [Primary source](https://datatracker.ietf.org/doc/rfc2616/)
- An HTTP cache can shorten the request and response chain by serving a stored response that applies to the request. [Primary source](https://datatracker.ietf.org/doc/rfc2616/)

## Extracted text segment 4

- RFC 2616 treats the major and minor components of an HTTP version as separate integers, so either component can contain multiple digits. [Primary source](https://datatracker.ietf.org/doc/rfc2616/)
- RFC 2616 requires HTTP/1.1 clients and servers that parse dates to accept three formats and to use only the RFC 1123 format when generating HTTP-date header values. [Primary source](https://datatracker.ietf.org/doc/rfc2616/)

## Extracted text segment 5

- RFC 2616 allows some HTTP headers to express a time as a whole number of seconds after the message was received. [Primary source](https://datatracker.ietf.org/doc/rfc2616/)
- HTTP/1.1 uses the Content-Type and Accept headers to describe the media type of content and negotiate which types a recipient can accept. [Primary source](https://datatracker.ietf.org/doc/rfc2616/)

## Extracted text segment 6

- RFC 2616 defines HTTP content negotiation weights on a scale from 0 to 1. [Primary source](https://datatracker.ietf.org/doc/rfc2616/)
- RFC 2616 describes product tokens as a way for applications to identify their software and version. [Primary source](https://datatracker.ietf.org/doc/rfc2616/)

## Extracted text segment 7

- RFC 2616 requires HTTP/1.1 recipients to support chunked transfer coding so senders can transmit message bodies whose lengths are unknown in advance. [Primary source](https://datatracker.ietf.org/doc/rfc2616/)
- In HTTP/1.1, the first digit of the three-digit status code identifies the response class. [Primary source](https://datatracker.ietf.org/doc/rfc2616/)

## Extracted text segment 8

- HTTP/1.1 uses the first digit of an unrecognized status code to select the equivalent x00 code. [Primary source](https://datatracker.ietf.org/doc/rfc2616/)
- HTTP/1.1 requires servers to answer pipelined requests in the order they arrived. [Primary source](https://datatracker.ietf.org/doc/rfc2616/)

## Extracted text segment 9

- RFC 2616 describes HTTP 100 (Continue) as a way for clients to check whether the origin server is willing to accept a request before sending its body. [Primary source](https://datatracker.ietf.org/doc/rfc2616/)
- RFC 2616 defines OPTIONS as a way for clients to discover the communication options for a resource or the capabilities of a server. [Primary source](https://datatracker.ietf.org/doc/rfc2616/)

## Extracted text segment 10

- RFC 2616 describes conditional GET as a way to refresh cached data while avoiding unnecessary transfers. [Primary source](https://datatracker.ietf.org/doc/rfc2616/)
- RFC 2616 defines PUT as a request to store the supplied entity at the URI specified in the request. [Primary source](https://datatracker.ietf.org/doc/rfc2616/)

## Extracted text segment 11

- RFC 2616 requires the origin server to create the resource before sending an HTTP 201 response. [Primary source](https://datatracker.ietf.org/doc/rfc2616/)
- RFC 2616 defines HTTP 202 as acceptance of a request whose processing is still pending. [Primary source](https://datatracker.ietf.org/doc/rfc2616/)

## Extracted text segment 12

- RFC 2616 defines HTTP 307 as a temporary redirect and advises clients to keep using the original request URI for future requests. [Primary source](https://datatracker.ietf.org/doc/rfc2616/)
- RFC 2616 requires a 405 Method Not Allowed response to include an Allow header listing the methods supported by the requested resource. [Primary source](https://datatracker.ietf.org/doc/rfc2616/)

## Extracted text segment 13

- RFC 2616 describes HTTP 503 as a temporary inability to handle a request due to overload or maintenance. [Primary source](https://datatracker.ietf.org/doc/rfc2616/)
- In agent-driven content negotiation, the user agent chooses a representation from the options listed in the origin server's initial response. [Primary source](https://datatracker.ietf.org/doc/rfc2616/)

## Extracted text segment 14

- RFC 2616 requires a cache to mark a stale response with a Warning header so client software can alert the user. [Primary source](https://datatracker.ietf.org/doc/rfc2616/)
- RFC 2616 defines the Age header as a cache's estimate of the time elapsed since the origin server generated or revalidated the response. [Primary source](https://datatracker.ietf.org/doc/rfc2616/)

## Extracted text segment 15

- RFC 2616 gives the Cache-Control max-age directive precedence over the Expires header when calculating a response's freshness lifetime. [Primary source](https://datatracker.ietf.org/doc/rfc2616/)
- RFC 2616 requires a strong cache validator for a byte-range retrieval to avoid combining inconsistent parts of a response. [Primary source](https://datatracker.ietf.org/doc/rfc2616/)

## Extracted text segment 16

- An HTTP cache stores response information so it can reuse that information when answering future requests. [Primary source](https://datatracker.ietf.org/doc/rfc2616/)
- When a validation request returns HTTP 304, the cache uses its stored entity body as the body of the response it sends to the client. [Primary source](https://datatracker.ietf.org/doc/rfc2616/)

## Extracted text segment 17

- RFC 2616 permits a cache to combine byte ranges of the same entity when both responses have cache validators that match under strong comparison. [Primary source](https://datatracker.ietf.org/doc/rfc2616/)
- RFC 2616 specifies that the Vary header identifies which request headers the server used to select a cacheable representation. [Primary source](https://datatracker.ietf.org/doc/rfc2616/)

## Extracted text segment 18

- RFC 2616 assigns a media type the quality factor of the most specific matching range in the Accept header. [Primary source](https://datatracker.ietf.org/doc/rfc2616/)
- The HTTP Age response header reports the sender's estimate, in seconds, of the time since the origin server generated or revalidated the response. [Primary source](https://datatracker.ietf.org/doc/rfc2616/)

## Extracted text segment 19

- RFC 2616 defines no-store to help prevent accidental disclosure or retention of sensitive information by caches. [Primary source](https://datatracker.ietf.org/doc/rfc2616/)
- RFC 2616 requires a cache to successfully revalidate a response with the origin server before reuse when no-cache is specified without field names. [Primary source](https://datatracker.ietf.org/doc/rfc2616/)

## Extracted text segment 20

- RFC 2616 requires a cache to revalidate a stale response with the origin server before reuse when the response carries the must-revalidate directive. [Primary source](https://datatracker.ietf.org/doc/rfc2616/)
- HTTP Content-Encoding allows a document to be compressed while retaining its underlying media type. [Primary source](https://datatracker.ietf.org/doc/rfc2616/)

## Extracted text segment 21

- RFC 2616 says that when Content-Language is absent, the content is considered intended for audiences of all languages. [Primary source](https://datatracker.ietf.org/doc/rfc2616/)
- RFC 2616 defines Content-Range as identifying where a partial response body belongs within the full entity body. [Primary source](https://datatracker.ietf.org/doc/rfc2616/)

## Extracted text segment 22

- RFC 2616 defines the Expires header as the time after which a response is considered stale. [Primary source](https://datatracker.ietf.org/doc/rfc2616/)
- RFC 2616 describes how If-Match uses entity tags to protect against updates to the wrong version of a resource. [Primary source](https://datatracker.ietf.org/doc/rfc2616/)

## Extracted text segment 23

- RFC 2616 describes If-None-Match as a way to revalidate cached responses using entity tags and reduce transaction overhead. [Primary source](https://datatracker.ietf.org/doc/rfc2616/)
- RFC 2616 specifies that a server supporting range requests should return the requested portion when the If-Range entity tag matches the current entity tag. [Primary source](https://datatracker.ietf.org/doc/rfc2616/)

## Extracted text segment 24

- The HTTP/1.1 Range header lets clients retrieve parts of large entities and resume transfers after a partial failure. [Primary source](https://datatracker.ietf.org/doc/rfc2616/)
- In HTTP/1.1, the Upgrade header lets a client advertise other protocols it supports so the server can choose whether to switch. [Primary source](https://datatracker.ietf.org/doc/rfc2616/)

## Extracted text segment 25

- RFC 2616 defines Vary as the header that identifies which request fields a cache uses to decide whether it can reuse a fresh response without revalidation. [Primary source](https://datatracker.ietf.org/doc/rfc2616/)
- RFC 2616 requires gateways and proxies to use the Via header to record intermediaries and protocols along the request and response path. [Primary source](https://datatracker.ietf.org/doc/rfc2616/)

## Extracted text segment 26

- RFC 2616's security considerations explain HTTP/1.1 security limitations to application developers, information providers, and users. [Primary source](https://datatracker.ietf.org/doc/rfc2616/)
- RFC 2616 recommends protecting proxy caches as sensitive information because cached content can persist after an HTTP request ends. [Primary source](https://datatracker.ietf.org/doc/rfc2616/)

## Extracted text segment 27

- RFC 2616 defines both the message/http and application/http media types. [Primary source](https://datatracker.ietf.org/doc/rfc2616/)
- The message/http media type carries a single HTTP request or response subject to MIME line length and encoding restrictions. [Primary source](https://datatracker.ietf.org/doc/rfc2616/)

## Extracted text segment 28

- HTTP/1.1 uses multipart/byteranges to carry multiple byte ranges in a single 206 Partial Content response. [Primary source](https://datatracker.ietf.org/doc/rfc2616/)
- RFC 2616 requires HTTP/1.1 implementations to perform all expiration calculations in GMT. [Primary source](https://datatracker.ietf.org/doc/rfc2616/)

## Extracted text segment 29

- RFC 2616 explains that the HTTP/1.1 Host header helps servers distinguish between websites that share a single IP address. [Primary source](https://datatracker.ietf.org/doc/rfc2616/)
- RFC 2616 makes HTTP/1.1 connections persistent by default and defines Connection: close to signal that a connection should close. [Primary source](https://datatracker.ietf.org/doc/rfc2616/)
