---
type: document
title: "Bug #1517226 “Remote double-free and memory corruption vulnerabi...” : Bugs : dhcpcd package : Ubuntu"
resource: https://bugs.launchpad.net/ubuntu/+source/dhcpcd/+bug/1517226
description: Findings from the retrieved public document.
source_sha256: a59228f370deeccf8cd8fe470496f643dc452932b1dd1852addf2ec95eaa399c
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- The reporter identified remote memory corruption vulnerabilities in dhcpcd's DHCP message parser and its helper functions through AFL fuzzing and manual code inspection. [Primary source](https://bugs.launchpad.net/ubuntu/+source/dhcpcd/+bug/1517226)
- The Ubuntu security update changelog records fixes for out-of-bounds reads and writes and use-after-free issues in dhcpcd's handling of DHCP messages. [Primary source](https://bugs.launchpad.net/ubuntu/+source/dhcpcd/+bug/1517226)
