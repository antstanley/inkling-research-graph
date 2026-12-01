---
type: document
title: "Fedora Linux 45 FIDO2 Lab Guide - Fedora Magazine"
resource: https://fedoramagazine.org/fedora-linux-45-fido2-lab-guide/
description: Findings from the retrieved public document.
source_sha256: 844e789f252b23e711ecba4d11d095bfb0c49eeef5d59feb9d218d7bd9f58a28
reading_scope: Full extracted publisher body
reviewed_chunks: 3
---

## Extracted text segment 1

- The Fedora Linux 45 lab used separate FIDO2 enrollments for disk unlocking and local account authentication. LUKS handled the encrypted volume, and PAM handled the local account. [Primary source](https://fedoramagazine.org/fedora-linux-45-fido2-lab-guide/)
- The author reports that two Yubico Security Key NFC devices completed the tests across all four USB ports on a single Dell Latitude E6430 ATG. [Primary source](https://fedoramagazine.org/fedora-linux-45-fido2-lab-guide/)

## Extracted text segment 2

- The lab used separate records for FIDO2 account authentication and LUKS disk unlocking. [Primary source](https://fedoramagazine.org/fedora-linux-45-fido2-lab-guide/)
- The author reports that both uTrust keys intermittently failed to unlock the disk during repeated boot tests, including attempts with a key connected before startup. [Primary source](https://fedoramagazine.org/fedora-linux-45-fido2-lab-guide/)

## Extracted text segment 3

- The design uses a registered hardware key and PIN to reduce routine use of a reusable account password while retaining password fallback. [Primary source](https://fedoramagazine.org/fedora-linux-45-fido2-lab-guide/)
- The report documents a successful SSH login and reconnection from Windows to Fedora using a Yubico FIDO2 key with PIN and touch. [Primary source](https://fedoramagazine.org/fedora-linux-45-fido2-lab-guide/)
