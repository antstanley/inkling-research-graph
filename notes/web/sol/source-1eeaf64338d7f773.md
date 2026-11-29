---
type: document
title: "Btrfs Subvolume Quota Groups"
resource: http://sensille.com/qgroups.pdf
description: Findings from the retrieved public document.
source_sha256: c1fc34f4c8c22b4bddd0d8a4f2896852907801796dbf6a5bff8d6f872b1afab7
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- Btrfs quota groups can contain lower-level quota groups, allowing storage limits to be applied across a hierarchy of subvolumes. [Primary source](http://sensille.com/qgroups.pdf)
- A Btrfs quota group's exclusive space indicates how much storage would be freed if all its subvolumes were deleted. [Primary source](http://sensille.com/qgroups.pdf)

## Extracted text segment 2

- The final accounting pass updates exclusive counts for untagged quota groups. [Primary source](http://sensille.com/qgroups.pdf)
- The Btrfs quota implementation described estimates space needs and reserves that space when an operation starts. [Primary source](http://sensille.com/qgroups.pdf)
