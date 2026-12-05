---
type: document
title: "rmp_serde - Rust"
resource: https://docs.rs/rmp-serde/latest/rmp_serde/
description: Findings from the retrieved public document.
source_sha256: eecd5bec8d6db4483204171080cdebdbc175ccab22062770f9a3de9fafa55635
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- The crate integrates Rust’s MessagePack library with Serde to serialize and deserialize built-in types, standard library types, and custom data structures. [Primary source](https://docs.rs/rmp-serde/latest/rmp_serde/)
- The crate documentation reports about 50% storage overhead when Serde’s default derived implementations encode byte collections as arrays instead of binary data. [Primary source](https://docs.rs/rmp-serde/latest/rmp_serde/)
