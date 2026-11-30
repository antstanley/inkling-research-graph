---
type: document
title: "draft-handrews-json-schema-hyperschema-02"
resource: https://datatracker.ietf.org/doc/html/draft-handrews-json-schema-hyperschema-02
description: Findings from the retrieved public document.
source_sha256: 08d7b47fc3d578158d41f92c29210f37b309405f0e4e4b2a864c28164e2546e0
reading_scope: Full extracted publisher body
reviewed_chunks: 8
---

## Extracted text segment 1

- JSON Hyper-Schema defines a vocabulary for adding hyperlink annotations to JSON documents. [Primary source](https://datatracker.ietf.org/doc/html/draft-handrews-json-schema-hyperschema-02)
- The draft defines the Link Description Object as its primary way to specify links and uses it to serialize the abstract link model from RFC 8288. [Primary source](https://datatracker.ietf.org/doc/html/draft-handrews-json-schema-hyperschema-02)

## Extracted text segment 2

- A JSON Hyper-Schema implementation can generate fully resolved links from a hyper-schema and a JSON instance, with client input in some cases. [Primary source](https://datatracker.ietf.org/doc/html/draft-handrews-json-schema-hyperschema-02)
- When a URI cannot fully identify the link context, the draft recommends using the document URI together with a separate JSON Pointer. [Primary source](https://datatracker.ietf.org/doc/html/draft-handrews-json-schema-hyperschema-02)

## Extracted text segment 3

- The JSON Hyper-Schema draft defines templatePointers as a way to change where matching URI template variables are resolved. [Primary source](https://datatracker.ietf.org/doc/html/draft-handrews-json-schema-hyperschema-02)
- The JSON Hyper-Schema draft requires user agents to interpret returned data using the media type supplied by the response. [Primary source](https://datatracker.ietf.org/doc/html/draft-handrews-json-schema-hyperschema-02)

## Extracted text segment 4

- The JSON Hyper-Schema draft requires implementations to support link lookup by either attachment pointer or context pointer. [Primary source](https://datatracker.ietf.org/doc/html/draft-handrews-json-schema-hyperschema-02)
- The JSON Hyper-Schema draft requires each response to link to its own hyper-schema or hyper-schemas. [Primary source](https://datatracker.ietf.org/doc/html/draft-handrews-json-schema-hyperschema-02)

## Extracted text segment 5

- The draft says that authoritative answers about context-based link discovery and collection identification require processing the full schema and instance documents. [Primary source](https://datatracker.ietf.org/doc/html/draft-handrews-json-schema-hyperschema-02)
- A JSON Hyper-Schema client can use headerSchema to learn which languages the server supports before sending its first HTTP request. [Primary source](https://datatracker.ietf.org/doc/html/draft-handrews-json-schema-hyperschema-02)

## Extracted text segment 6

- The example allows a data-only item to pass validation before creation. Its self link requires the identifier assigned by the server. [Primary source](https://datatracker.ietf.org/doc/html/draft-handrews-json-schema-hyperschema-02)
- The draft describes how a single JSON Hyper-Schema link can accept both URI template input and a submission payload for the same operation. [Primary source](https://datatracker.ietf.org/doc/html/draft-handrews-json-schema-hyperschema-02)

## Extracted text segment 7

- In the JSON Hyper-Schema draft’s pagination example, the self link includes the offset and limit used to retrieve the current page. [Primary source](https://datatracker.ietf.org/doc/html/draft-handrews-json-schema-hyperschema-02)
- The draft treats link attributes that describe a target resource as advisory and directs clients to rely on authoritative information from the target’s response. [Primary source](https://datatracker.ietf.org/doc/html/draft-handrews-json-schema-hyperschema-02)

## Extracted text segment 8

- JSON Hyper-Schema describes one API resource and its associated links at a time. [Primary source](https://datatracker.ietf.org/doc/html/draft-handrews-json-schema-hyperschema-02)
- Versioned schema URIs can support content negotiation when the media type has a parameter for identifying the schema. [Primary source](https://datatracker.ietf.org/doc/html/draft-handrews-json-schema-hyperschema-02)
