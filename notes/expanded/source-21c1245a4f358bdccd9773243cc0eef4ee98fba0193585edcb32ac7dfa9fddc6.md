---
type: Research Paper
title: "Performance in the Courtroom: Automated Processing and Visualization of Appeal Court Decisions in France"
description: Findings and coverage from a chunked review of the extracted scientific text.
resource: https://arxiv.org/pdf/2006.06251v3
tags: [academic, literature-review]
review_scope: "All extracted PDF text, by page. Includes references and appendices. Text was extracted in PDF content order. Embedded equation image metadata was excluded."
source_sha256: d30e5793eb093caf05467b046815242081e9fa0e61613bea40af96ad465d5e78
reviewed_chunks: 3
extracted_characters: 27959
source_id: source-21c1245a4f358bdccd9773243cc0eef4ee98fba0193585edcb32ac7dfa9fddc6
openalex_crosswalk: unresolved
sources:
  - id: finding-1
    resource: https://arxiv.org/pdf/2006.06251v3#page=2
  - id: finding-2
    resource: https://arxiv.org/pdf/2006.06251v3#page=2
  - id: finding-3
    resource: https://arxiv.org/pdf/2006.06251v3#page=3
  - id: finding-4
    resource: https://arxiv.org/pdf/2006.06251v3#page=3
  - id: finding-5
    resource: https://arxiv.org/pdf/2006.06251v3#page=5
  - id: finding-6
    resource: https://arxiv.org/pdf/2006.06251v3#page=5

---

# Findings

- The authors report collecting 40,000 rich-text files from Légifrance and selecting 17,215 cases for analysis. They limited the sample to final civil appellate decisions and excluded procedural rulings.[^finding-1]
- The authors compared judgment structure across jurisdictions using graphs that linked consecutive sentences. They used recurring text to identify shared document sections despite variation in wording and section markers.[^finding-2]
- The authors used Jaro similarity to group near-matching text in their document graphs and applied Polyglot named entity recognition within party-specific segments to identify counsel.[^finding-3]
- The authors used keywords in judgment conclusions to classify appeal outcomes. They report that 570 of 5,832 conclusions contained markers for both outcomes, so they assigned the label with more keyword matches.[^finding-4]
- The authors extracted statutory citations from judgments and used shared citations to link cases in a graph. They report that requiring more shared citations produced smaller graphs.[^finding-5]
- The authors report that some citation-based communities grouped cases with similar appeal outcomes. They used the community-level win and loss rates as a proxy for difficulty from the appellant’s perspective.[^finding-6]

# Coverage

All extracted PDF text, by page. Includes references and appendices. Text was extracted in PDF content order. Embedded equation image metadata was excluded. All 3 chunks passed evidence checks. Image-only material lies outside the extraction scope. Performance findings report the authors’ experiments.

This work is identified by its primary source URL and SHA-256. The OpenAlex crosswalk is recorded separately when verified.


**Citing edition.** The primary bibliography identifies the arXiv family. The review covers 2006.06251v3 as a representative of the cited work. [Citing source 1](https://arxiv.org/pdf/2108.07258v3#page=166).

[^finding-1]: [Chunk 1 supporting passage](https://arxiv.org/pdf/2006.06251v3#page=2).
[^finding-2]: [Chunk 1 supporting passage](https://arxiv.org/pdf/2006.06251v3#page=2).
[^finding-3]: [Chunk 2 supporting passage](https://arxiv.org/pdf/2006.06251v3#page=3).
[^finding-4]: [Chunk 2 supporting passage](https://arxiv.org/pdf/2006.06251v3#page=3).
[^finding-5]: [Chunk 3 supporting passage](https://arxiv.org/pdf/2006.06251v3#page=5).
[^finding-6]: [Chunk 3 supporting passage](https://arxiv.org/pdf/2006.06251v3#page=5).
