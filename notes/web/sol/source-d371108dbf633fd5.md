---
type: document
title: "Understanding Certification Path Construction"
resource: https://www.oasis-pki.org/pdfs/Understanding_Path_construction-DS2.pdf
description: Findings from the retrieved public document.
source_sha256: e7d3eecccce8a4ce70c749e220913b12c38aa875a15bd5add78e809e91555c62
reading_scope: Full extracted publisher body
reviewed_chunks: 5
---

## Extracted text segment 1

- The paper focuses on Version 3 public key certificates as defined in the fourth edition of X.509. [Primary source](https://www.oasis-pki.org/pdfs/Understanding_Path_construction-DS2.pdf)
- Name chaining requires the subject name of each certificate before the target to match the issuer name of the next certificate in the path. [Primary source](https://www.oasis-pki.org/pdfs/Understanding_Path_construction-DS2.pdf)

## Extracted text segment 2

- In forward certification path construction, the issuer distinguished name in the end-entity certificate is used to locate the issuing CA’s certificate. [Primary source](https://www.oasis-pki.org/pdfs/Understanding_Path_construction-DS2.pdf)
- In key identifier chaining, each certificate’s subject key identifier should match the authority key identifier of the next certificate in the path. [Primary source](https://www.oasis-pki.org/pdfs/Understanding_Path_construction-DS2.pdf)

## Extracted text segment 3

- The fourth edition of X.509 defines the pkiPath attribute for storing partial or complete certification paths. [Primary source](https://www.oasis-pki.org/pdfs/Understanding_Path_construction-DS2.pdf)
- In a strict CA hierarchy, forward path construction typically starts at the target certificate and works toward a recognized trust anchor. [Primary source](https://www.oasis-pki.org/pdfs/Understanding_Path_construction-DS2.pdf)

## Extracted text segment 4

- The PKI Forum identifies reverse certification path construction as the preferred approach for distributed trust models. [Primary source](https://www.oasis-pki.org/pdfs/Understanding_Path_construction-DS2.pdf)
- The PKI Forum explains that applying selected validation criteria during path construction can eliminate candidates before full validation. [Primary source](https://www.oasis-pki.org/pdfs/Understanding_Path_construction-DS2.pdf)

## Extracted text segment 5

- The white paper recommends prioritizing shorter certification paths when no other criteria take precedence. [Primary source](https://www.oasis-pki.org/pdfs/Understanding_Path_construction-DS2.pdf)
- The white paper recommends comparing certificates directly to detect reuse because a certificate authority can have multiple active certificates with the same subject distinguished name. [Primary source](https://www.oasis-pki.org/pdfs/Understanding_Path_construction-DS2.pdf)
