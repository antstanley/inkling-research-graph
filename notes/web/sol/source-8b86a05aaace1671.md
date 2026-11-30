---
type: document
title: "RFC 3367 - Common Name Resolution Protocol (CNRP)"
resource: https://datatracker.ietf.org/doc/rfc3367/
description: Findings from the retrieved public document.
source_sha256: d4338c5f9403e92f62cdee8f612d899f3940a9c26806afed3a917ad7c9db86be
reading_scope: Full extracted publisher body
reviewed_chunks: 6
---

## Extracted text segment 1

- RFC 3367 defines CNRP so client applications can communicate with services that resolve common names. [Primary source](https://datatracker.ietf.org/doc/rfc3367/)
- CNRP encodes requests and responses in XML using the document type definition in RFC 3367. [Primary source](https://datatracker.ietf.org/doc/rfc3367/)

## Extracted text segment 2

- A CNRP client can use an initial query to retrieve an XML document describing the query properties a database supports. [Primary source](https://datatracker.ietf.org/doc/rfc3367/)
- CNRP represents objects as lists of named, typed properties with string values. [Primary source](https://datatracker.ietf.org/doc/rfc3367/)

## Extracted text segment 3

- CNRP queries can use logical OR to match any of several values for the same property. [Primary source](https://datatracker.ietf.org/doc/rfc3367/)
- A CNRP proxy can merge result sets from multiple services into one response for the client. [Primary source](https://datatracker.ietf.org/doc/rfc3367/)

## Extracted text segment 4

- A CNRP Status object in a results set carries a status code and a description. [Primary source](https://datatracker.ietf.org/doc/rfc3367/)
- CNRP referrals let clients contact another service to retrieve additional results for a query. [Primary source](https://datatracker.ietf.org/doc/rfc3367/)

## Extracted text segment 5

- RFC 3367 uses an XML Service element to let a CNRP service describe itself in response to a client request. [Primary source](https://datatracker.ietf.org/doc/rfc3367/)
- The RFC 3367 query example shows that a CNRP response can contain both a referral and a non-fatal error. [Primary source](https://datatracker.ietf.org/doc/rfc3367/)

## Extracted text segment 6

- RFC 3367 specifies that the lat-long geography type expresses latitude and longitude in decimal degrees. [Primary source](https://datatracker.ietf.org/doc/rfc3367/)
- RFC 3367 requires status code 2.1.0 when a query succeeds and returns zero matches. [Primary source](https://datatracker.ietf.org/doc/rfc3367/)
