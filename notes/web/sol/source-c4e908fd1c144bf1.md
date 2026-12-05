---
type: document
title: "RFC 2227 - Simple Hit-Metering and Usage-Limiting for HTTP"
resource: https://datatracker.ietf.org/doc/rfc2227/
description: Findings from the retrieved public document.
source_sha256: 951da384b310ed373aa93cbdafa13b6dc387422143ca0dee56581d4100b85408
reading_scope: Full extracted publisher body
reviewed_chunks: 6
---

## Extracted text segment 1

- RFC 2227 proposes an HTTP Meter header that lets participating proxy caches report accumulated hit counts to origin servers. [Primary source](https://datatracker.ietf.org/doc/rfc2227/)
- RFC 2227 lets an origin server limit how many times a proxy cache can use a stored response before revalidating it. [Primary source](https://datatracker.ietf.org/doc/rfc2227/)

## Extracted text segment 2

- RFC 2227 counts HTTP 304 responses toward a shared proxy cache entry’s reuse total. [Primary source](https://datatracker.ietf.org/doc/rfc2227/)
- RFC 2227 negotiates hit metering and usage limits hop by hop between proxies and their upstream servers. [Primary source](https://datatracker.ietf.org/doc/rfc2227/)

## Extracted text segment 3

- RFC 2227 describes hit-metering as a way for origin servers to estimate how many distinct users access a resource. [Primary source](https://datatracker.ietf.org/doc/rfc2227/)
- RFC 2227 requires proxies to send usage reports in conditional requests so the origin server can identify the resource instance being counted. [Primary source](https://datatracker.ietf.org/doc/rfc2227/)

## Extracted text segment 4

- RFC 2227 defines the Meter header so origin servers and proxy caches can negotiate hit metering and usage limits. [Primary source](https://datatracker.ietf.org/doc/rfc2227/)
- A proxy that participates in hit metering tracks uses and reuses in separate counters for each cached response. [Primary source](https://datatracker.ietf.org/doc/rfc2227/)

## Extracted text segment 5

- RFC 2227 counts a Range request as a use or reuse only if the response includes byte zero of the resource. [Primary source](https://datatracker.ietf.org/doc/rfc2227/)
- RFC 2227 calls for separate hit counts for each combination of request header values selected by Vary, even when the combinations share an entity tag. [Primary source](https://datatracker.ietf.org/doc/rfc2227/)

## Extracted text segment 6

- RFC 2227 describes tracking ad referrals by embedding the referring site in a redirect URI, which works even when the client disables the HTTP Referer header. [Primary source](https://datatracker.ietf.org/doc/rfc2227/)
- RFC 2227 suggests that proxies can limit the forwarding of usage counts to reports from authenticated or approved proxies to reduce the risk of inflated counts. [Primary source](https://datatracker.ietf.org/doc/rfc2227/)
