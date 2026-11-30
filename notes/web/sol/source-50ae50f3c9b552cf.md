---
type: document
title: "draft-bhutton-json-schema-01"
resource: https://datatracker.ietf.org/doc/html/draft-bhutton-json-schema-01
description: Findings from the retrieved public document.
source_sha256: 24aa8b4eb2bdc0dd3ef435a128616a4708fdd297310688382517cdccdfba2e2b
reading_scope: Full extracted publisher body
reviewed_chunks: 10
---

## Extracted text segment 1

- The draft defines application/schema+json as a media type for describing the structure of JSON data. [Primary source](https://datatracker.ietf.org/doc/html/draft-bhutton-json-schema-01)
- The draft defines a JSON Schema dialect as a set of vocabularies whose support requirements are specified in a meta-schema. [Primary source](https://datatracker.ietf.org/doc/html/draft-bhutton-json-schema-01)

## Extracted text segment 2

- Meta-schemas validate JSON Schemas and declare the vocabularies those schemas use. [Primary source](https://datatracker.ietf.org/doc/html/draft-bhutton-json-schema-01)
- Applicator keywords evaluate subschemas against parts of a JSON instance and combine the results. [Primary source](https://datatracker.ietf.org/doc/html/draft-bhutton-json-schema-01)

## Extracted text segment 3

- JSON Schema applicators determine whether additional schemas are evaluated at the current instance location or at a child location. [Primary source](https://datatracker.ietf.org/doc/html/draft-bhutton-json-schema-01)
- JSON Schema implementations return a single Boolean result when evaluating an instance against schema assertions. [Primary source](https://datatracker.ietf.org/doc/html/draft-bhutton-json-schema-01)

## Extracted text segment 4

- The $schema keyword identifies a JSON Schema dialect and its meta-schema, which defines the valid syntax for schemas in that dialect. [Primary source](https://datatracker.ietf.org/doc/html/draft-bhutton-json-schema-01)
- The $vocabulary keyword lists the vocabularies available to schemas using a meta-schema and marks each one as required or optional. [Primary source](https://datatracker.ietf.org/doc/html/draft-bhutton-json-schema-01)

## Extracted text segment 5

- JSON Schema resolves $ref against the current base URI and can resolve the reference when the schema loads. [Primary source](https://datatracker.ietf.org/doc/html/draft-bhutton-json-schema-01)
- The $defs keyword gives schema authors a place to store reusable subschemas within a larger JSON Schema. [Primary source](https://datatracker.ietf.org/doc/html/draft-bhutton-json-schema-01)

## Extracted text segment 6

- A Compound Schema Document packages multiple JSON Schema resources in one JSON document to make them easier to transport. [Primary source](https://datatracker.ietf.org/doc/html/draft-bhutton-json-schema-01)
- In a document with multiple schema resources, a resource without a declared dialect must be processed using the dialect of its enclosing resource. [Primary source](https://datatracker.ietf.org/doc/html/draft-bhutton-json-schema-01)

## Extracted text segment 7

- JSON Schema's prefixItems validates array elements against subschemas at corresponding positions. [Primary source](https://datatracker.ietf.org/doc/html/draft-bhutton-json-schema-01)
- JSON Schema requires contains to evaluate every array element so other keywords can use the complete set of match annotations. [Primary source](https://datatracker.ietf.org/doc/html/draft-bhutton-json-schema-01)

## Extracted text segment 8

- The specification defines four JSON Schema validation output formats called Flag, Basic, Detailed, and Verbose. [Primary source](https://datatracker.ietf.org/doc/html/draft-bhutton-json-schema-01)
- The specification requires validation output to include a boolean field named valid that reports the overall result. [Primary source](https://datatracker.ietf.org/doc/html/draft-bhutton-json-schema-01)

## Extracted text segment 9

- The schema identification example uses $id for the root schema and subschemas and uses $anchor to define named URI fragments. [Primary source](https://datatracker.ietf.org/doc/html/draft-bhutton-json-schema-01)
- The specification describes how bundling external schema resources under $defs can preserve validation and annotation results when the resources have absolute IDs and static references resolve against canonical resource URIs. [Primary source](https://datatracker.ietf.org/doc/html/draft-bhutton-json-schema-01)

## Extracted text segment 10

- The draft’s general-use meta-schema rejects schemas that use keywords beginning with unevaluated. [Primary source](https://datatracker.ietf.org/doc/html/draft-bhutton-json-schema-01)
- The draft defines minDate through an extension vocabulary as requiring the instance date to be on or after the date specified in the schema. [Primary source](https://datatracker.ietf.org/doc/html/draft-bhutton-json-schema-01)
