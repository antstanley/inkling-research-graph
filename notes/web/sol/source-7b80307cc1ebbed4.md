---
type: document
title: "RFC 6112 - Anonymity Support for Kerberos"
resource: https://datatracker.ietf.org/doc/rfc6112/
description: Findings from the retrieved public document.
source_sha256: 5a7fb392681be64f1be861692bf05119d35cf4bc24069c700fcda03b7e892ecd
reading_scope: Full extracted publisher body
reviewed_chunks: 3
---

## Extracted text segment 1

- RFC 6112 defines Kerberos extensions that let clients protect communication with an application service while keeping their individual identities private. [Primary source](https://datatracker.ietf.org/doc/rfc6112/)
- RFC 6112 specifies that tickets issued through anonymous PKINIT carry the anonymous realm in the client realm field. [Primary source](https://datatracker.ietf.org/doc/rfc6112/)

## Extracted text segment 2

- RFC 6112 limits Kerberos anonymity to clients. [Primary source](https://datatracker.ietf.org/doc/rfc6112/)
- RFC 6112 forms the anonymous PKINIT ticket session key by combining the KDC contribution key with the reply key. [Primary source](https://datatracker.ietf.org/doc/rfc6112/)

## Extracted text segment 3

- Kerberos clients that require anonymity must verify that the returned ticket is anonymous because key distribution centers ignore unknown options. [Primary source](https://datatracker.ietf.org/doc/rfc6112/)
- RFC 6112 explains that transport or network layer security between the client and server can make it harder to link a ticket to a user. [Primary source](https://datatracker.ietf.org/doc/rfc6112/)
