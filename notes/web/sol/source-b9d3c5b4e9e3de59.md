---
type: document
title: "draft-ietf-dnsop-svcb-https-12"
resource: https://datatracker.ietf.org/doc/html/draft-ietf-dnsop-svcb-https
description: Findings from the retrieved public document.
source_sha256: 7c7face2db049f9b3b95c71119347edee162fee1b25ff0b79eb3ee67557de1a6
reading_scope: Full extracted publisher body
reviewed_chunks: 8
---

## Extracted text segment 1

- The draft defines SVCB and HTTPS DNS records to help clients discover connection information for network services, including HTTP origins. [Primary source](https://datatracker.ietf.org/doc/html/draft-ietf-dnsop-svcb-https)
- SVCB ServiceMode associates connection parameters with individual alternative endpoints, allowing endpoints for the same service to advertise different configurations. [Primary source](https://datatracker.ietf.org/doc/html/draft-ietf-dnsop-svcb-https)

## Extracted text segment 2

- SVCB AliasMode lets operators alias a specific service at the DNS zone apex. [Primary source](https://datatracker.ietf.org/doc/html/draft-ietf-dnsop-svcb-https)
- Each SVCB ServiceMode record pairs an alternative service endpoint with its connection parameters. [Primary source](https://datatracker.ietf.org/doc/html/draft-ietf-dnsop-svcb-https)

## Extracted text segment 3

- When a client connects through a proxy using an SVCB record and a named destination, it passes the final TargetName and port to the proxy, which handles any required address lookups. [Primary source](https://datatracker.ietf.org/doc/html/draft-ietf-dnsop-svcb-https)
- The specification advises authoritative DNS servers to include A, AAAA, and SVCB records for in-zone TargetNames in the Additional Section of an SVCB response. [Primary source](https://datatracker.ietf.org/doc/html/draft-ietf-dnsop-svcb-https)

## Extracted text segment 4

- A client considers a ServiceMode record compatible when it recognizes every mandatory key and their values indicate that a connection can be established. [Primary source](https://datatracker.ietf.org/doc/html/draft-ietf-dnsop-svcb-https)
- Server operators use the DNS TTL to specify when an HTTPS record expires. [Primary source](https://datatracker.ietf.org/doc/html/draft-ietf-dnsop-svcb-https)

## Extracted text segment 5

- Clients using an HTTPS resource record must support TLS Server Name Indication and send the origin name in the TLS ClientHello. [Primary source](https://datatracker.ietf.org/doc/html/draft-ietf-dnsop-svcb-https)
- The HTTPS resource record is designed to support services run by multiple independent operators, including content delivery networks and hosting providers. [Primary source](https://datatracker.ietf.org/doc/html/draft-ietf-dnsop-svcb-https)

## Extracted text segment 6

- The standard aims to shorten connection setup and improve user privacy. [Primary source](https://datatracker.ietf.org/doc/html/draft-ietf-dnsop-svcb-https)
- The standard requires clients to verify that an alternative endpoint is authoritative for the service. [Primary source](https://datatracker.ietf.org/doc/html/draft-ietf-dnsop-svcb-https)

## Extracted text segment 7

- The specification decodes the DNS zone-file character string before parsing its comma-separated values. [Primary source](https://datatracker.ietf.org/doc/html/draft-ietf-dnsop-svcb-https)
- SVCB records can signal a protocol upgrade, such as a switch to HTTP/2. [Primary source](https://datatracker.ietf.org/doc/html/draft-ietf-dnsop-svcb-https)

## Extracted text segment 8

- The SVCB conformance tests include an invalid record that repeats a parameter key. [Primary source](https://datatracker.ietf.org/doc/html/draft-ietf-dnsop-svcb-https)
- The version 12 change history records that Encrypted Client Hello moved to a separate draft and that the remaining references became informative. [Primary source](https://datatracker.ietf.org/doc/html/draft-ietf-dnsop-svcb-https)
