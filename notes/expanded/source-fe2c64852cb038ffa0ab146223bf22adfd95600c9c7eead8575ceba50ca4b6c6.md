---
type: Research Paper
title: "A Net Structure Based Relational Question Answerer: Description and Examples"
description: Findings and coverage from a chunked review of the extracted scientific text.
resource: https://www.ijcai.org/proceedings/1969/0033.pdf
tags: [academic, literature-review]
review_scope: "All extracted PDF text, by page. Includes references and appendices."
source_sha256: a91ceed99b1e43d76df4ddddb45c910ab9b87613b10cf667d4b522a7d347d007
reviewed_chunks: 5
extracted_characters: 43880
source_id: source-fe2c64852cb038ffa0ab146223bf22adfd95600c9c7eead8575ceba50ca4b6c6
openalex_crosswalk: unresolved
sources:
  - id: finding-1
    resource: https://www.ijcai.org/proceedings/1969/0033.pdf#page=1
  - id: finding-2
    resource: https://www.ijcai.org/proceedings/1969/0033.pdf#page=2
  - id: finding-3
    resource: https://www.ijcai.org/proceedings/1969/0033.pdf#page=7
  - id: finding-4
    resource: https://www.ijcai.org/proceedings/1969/0033.pdf#page=7
  - id: finding-5
    resource: https://www.ijcai.org/proceedings/1969/0033.pdf#page=10
  - id: finding-6
    resource: https://www.ijcai.org/proceedings/1969/0033.pdf#page=10
  - id: finding-7
    resource: https://www.ijcai.org/proceedings/1969/0033.pdf#page=20
  - id: finding-8
    resource: https://www.ijcai.org/proceedings/1969/0033.pdf#page=20
  - id: finding-9
    resource: https://www.ijcai.org/proceedings/1969/0033.pdf#page=20
  - id: finding-10
    resource: https://www.ijcai.org/proceedings/1969/0033.pdf#page=21

---

# Findings

- SAMENLAQ II represents facts as a network of directed edges. Relation labels are themselves nodes, so the network can store definitions of the relations it uses.[^finding-1]
- The interactive system lets users control how much effort it spends searching memory for additional information while answering a question.[^finding-2]
- In the geography demonstration, SAMENLAQ II first retrieves Worcester from an explicit fact about Boston. Once given a transitive definition of east of, it also infers Albany and Buffalo.[^finding-3]
- In the concept formation example, SAMENLAQ compares pairs of objects to identify a shared relational path and properties common to corresponding nodes.[^finding-4]
- The system stores a relational statement under its first argument and the converse under its second argument, so users can retrieve information from either end of the relation.[^finding-5]
- Users supply the facts and inference rules that govern deductions in SAMENLAQ II. Inconsistent premises or rules can therefore lead to inconsistent conclusions.[^finding-6]
- SAMENLAQ II uses context to interpret the relation large. In the authors’ example, it applies a population criterion to cities and a passenger capacity criterion to aircraft.[^finding-7]
- The authors describe extending the memory network so a statement can serve as a node. This lets the system represent relations involving more than two arguments and attach information to other statements.[^finding-8]
- MENS stores each item or structure only once. Structures that share a substructure therefore overlap in the memory network.[^finding-9]
- The authors report that SAMENLAQ II answers questions involving simple chains of inference and basic set theory. They propose using MENS to support more complex theorem proving.[^finding-10]

# Coverage

All extracted PDF text, by page. Includes references and appendices. All 5 chunks passed evidence checks. Image-only material lies outside the extraction scope. Performance findings report the authors’ experiments.

This work is identified by its primary source URL and SHA-256. The OpenAlex crosswalk is recorded separately when verified.


**Edition and bibliography.** The 1971 citing reference gives printed pages 325–345. The original IJCAI PDF also includes printed page 346 as physical page 22. Its Figure 9 shows the stored structures from the arithmetic lesson and underlines information inferred while answering questions. Physical page 21 carries 11 numbered references and a separate note naming a forthcoming RAND memorandum. [Printed bibliography](https://www.ijcai.org/proceedings/1969/0033.pdf#page=21). [Appendix Figure 9](https://www.ijcai.org/proceedings/1969/0033.pdf#page=22). [Citing bibliography](https://www.ijcai.org/Proceedings/71/Papers/047.pdf#page=12).

[^finding-1]: [Chunk 1 supporting passage](https://www.ijcai.org/proceedings/1969/0033.pdf#page=1).
[^finding-2]: [Chunk 1 supporting passage](https://www.ijcai.org/proceedings/1969/0033.pdf#page=2).
[^finding-3]: [Chunk 2 supporting passage](https://www.ijcai.org/proceedings/1969/0033.pdf#page=7).
[^finding-4]: [Chunk 2 supporting passage](https://www.ijcai.org/proceedings/1969/0033.pdf#page=7).
[^finding-5]: [Chunk 3 supporting passage](https://www.ijcai.org/proceedings/1969/0033.pdf#page=10).
[^finding-6]: [Chunk 3 supporting passage](https://www.ijcai.org/proceedings/1969/0033.pdf#page=10).
[^finding-7]: [Chunk 4 supporting passage](https://www.ijcai.org/proceedings/1969/0033.pdf#page=20).
[^finding-8]: [Chunk 4 supporting passage](https://www.ijcai.org/proceedings/1969/0033.pdf#page=20).
[^finding-9]: [Chunk 5 supporting passage](https://www.ijcai.org/proceedings/1969/0033.pdf#page=20).
[^finding-10]: [Chunk 5 supporting passage](https://www.ijcai.org/proceedings/1969/0033.pdf#page=21).
