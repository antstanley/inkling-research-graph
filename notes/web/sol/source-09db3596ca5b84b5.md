---
type: document
title: "Bug #376484 “incorrect wildcard certificate handling” : Bugs : firefox-3.0 package : Ubuntu"
resource: https://bugs.launchpad.net/ubuntu/+source/firefox-3.0/+bug/376484
description: Findings from the retrieved public document.
source_sha256: 1cb77b27a365011ef203fed39c47226f31a59ed15955db2d621032aa8efe6123
reading_scope: Full extracted publisher body
reviewed_chunks: 10
---

## Extracted text segment 1

- RFC 2818 describes a certificate wildcard as matching a single domain name component or part of one. [Primary source](https://bugs.launchpad.net/ubuntu/+source/firefox-3.0/+bug/376484)
- The bug reporter observed that Firefox 3.0.10 accepted a wildcard certificate for a hostname with an additional subdomain level. [Primary source](https://bugs.launchpad.net/ubuntu/+source/firefox-3.0/+bug/376484)

## Extracted text segment 2

- The Mozilla discussion cites reduced certificate needs for corporate intranets as a reason to preserve existing wildcard behavior. [Primary source](https://bugs.launchpad.net/ubuntu/+source/firefox-3.0/+bug/376484)
- The proposed NSS patch limits asterisk wildcard matching to the leftmost DNS label and treats asterisks elsewhere as literal characters. [Primary source](https://bugs.launchpad.net/ubuntu/+source/firefox-3.0/+bug/376484)

## Extracted text segment 3

- The NSS discussion describes the PORT_RegExp wrappers as using shell-style wildcard matching. [Primary source](https://bugs.launchpad.net/ubuntu/+source/firefox-3.0/+bug/376484)
- The reported post-patch test shows that a wildcard matched a single subdomain label under example.com. [Primary source](https://bugs.launchpad.net/ubuntu/+source/firefox-3.0/+bug/376484)

## Extracted text segment 4

- The proposed cert_TestHostName patch would allow a single wildcard, placed at the end of the first hostname component. [Primary source](https://bugs.launchpad.net/ubuntu/+source/firefox-3.0/+bug/376484)
- NSS libSSL delegates server certificate acceptance to a callback supplied by the application. [Primary source](https://bugs.launchpad.net/ubuntu/+source/firefox-3.0/+bug/376484)

## Extracted text segment 5

- The proposed NSS certificate-matching patch allows a single wildcard at the end of the first label in a fully qualified domain name with at least three labels. [Primary source](https://bugs.launchpad.net/ubuntu/+source/firefox-3.0/+bug/376484)
- A reviewer cautioned that some top-level domains require more than two dots for a dot-count restriction on certificate wildcards to be effective. [Primary source](https://bugs.launchpad.net/ubuntu/+source/firefox-3.0/+bug/376484)

## Extracted text segment 6

- The proposed NSS patch requires at least two dots after a certificate hostname wildcard, excluding any trailing dot from the count. [Primary source](https://bugs.launchpad.net/ubuntu/+source/firefox-3.0/+bug/376484)
- Kaspar reported that Internet Explorer rejected a bare wildcard for unqualified hostnames in both the certificate common name and the DNS subject alternative name. [Primary source](https://bugs.launchpad.net/ubuntu/+source/firefox-3.0/+bug/376484)

## Extracted text segment 7

- Nelson Bolyard reported that a live webmail server relied on NSS accepting a certificate wildcard that matched multiple hostname labels. [Primary source](https://bugs.launchpad.net/ubuntu/+source/firefox-3.0/+bug/376484)
- The proposed NSS patch v4 used an environment variable to let applications retain legacy certificate wildcard matching. [Primary source](https://bugs.launchpad.net/ubuntu/+source/firefox-3.0/+bug/376484)

## Extracted text segment 8

- The patch author described the certificate name matcher as intended for HTTPS and said other protocols could supply their own matching functions. [Primary source](https://bugs.launchpad.net/ubuntu/+source/firefox-3.0/+bug/376484)
- A Sun Java developer reported that JSSE allowed multiple wildcards within a single DNS label in a certificate. [Primary source](https://bugs.launchpad.net/ubuntu/+source/firefox-3.0/+bug/376484)

## Extracted text segment 9

- The cited RFC limits a certificate hostname wildcard to one DNS label or part of a label. [Primary source](https://bugs.launchpad.net/ubuntu/+source/firefox-3.0/+bug/376484)
- A Mozilla Bugzilla commenter reported that bug 500495 fixed the wildcard matching issue for Mozilla 1.9.0.13. [Primary source](https://bugs.launchpad.net/ubuntu/+source/firefox-3.0/+bug/376484)

## Extracted text segment 10

- A Mozilla Bugzilla comment records verification of the certificate behavior in Firefox 3.0.13 on Mac OS X 10.5. [Primary source](https://bugs.launchpad.net/ubuntu/+source/firefox-3.0/+bug/376484)
- A Bugzilla commenter reported that Google App Engine used a multi-level wildcard certificate that worked in Safari and in Firefox through version 3.0.12. [Primary source](https://bugs.launchpad.net/ubuntu/+source/firefox-3.0/+bug/376484)
