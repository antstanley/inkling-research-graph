---
type: document
title: "Working around accounts that expire with AAD Connect: REDUX - Undocumented Features"
resource: https://www.undocumented-features.com/2023/04/26/working-around-accounts-that-expire-with-aad-connect-redux/
description: Findings from the retrieved public document.
source_sha256: 0bc9636ff55bfb540591552585cf8da029a2b1344b6b3b9939013293721bf31d
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- The article explains that an expired on-premises Active Directory account can remain active in Azure AD when Password Hash Sync is enabled. [Primary source](https://www.undocumented-features.com/2023/04/26/working-around-accounts-that-expire-with-aad-connect-redux/)
- The article describes an inbound synchronization rule scoped to accounts that are enabled in the on-premises directory. [Primary source](https://www.undocumented-features.com/2023/04/26/working-around-accounts-that-expire-with-aad-connect-redux/)

## Extracted text segment 2

- The synchronization rule compares the on-premises account expiration date with the current system time when the rule runs. [Primary source](https://www.undocumented-features.com/2023/04/26/working-around-accounts-that-expire-with-aad-connect-redux/)
- The source recommends periodic full synchronizations because AAD Connect evaluates account expiration during synchronization. [Primary source](https://www.undocumented-features.com/2023/04/26/working-around-accounts-that-expire-with-aad-connect-redux/)
