---
type: Research Paper
title: "Generating Semantic Descriptions From Drawings of Scenes With Shadows"
description: Page-linked findings from the complete visual review of MIT AI Laboratory Technical Report 271.
resource: https://courses.grainger.illinois.edu/cs440/fa2024/lectures/csp-figs/waltz-thesis-1972.pdf
tags: [academic, literature-review]
review_scope: "Visual review of all 351 physical pages in the Illinois course facsimile. The PDF has no native text. The Bitsavers copy has the same SHA-256."
source_sha256: a1f02ace7c62d8d93dc0f62ade4d68f2e6764af5f1a86482b8e664f662a7bfc2
visual_reviewed_pages: 351
sources:
  - id: visual-4
    resource: https://courses.grainger.illinois.edu/cs440/fa2024/lectures/csp-figs/waltz-thesis-1972.pdf#page=4
  - id: visual-12
    resource: https://courses.grainger.illinois.edu/cs440/fa2024/lectures/csp-figs/waltz-thesis-1972.pdf#page=12
  - id: visual-17
    resource: https://courses.grainger.illinois.edu/cs440/fa2024/lectures/csp-figs/waltz-thesis-1972.pdf#page=17
  - id: visual-40
    resource: https://courses.grainger.illinois.edu/cs440/fa2024/lectures/csp-figs/waltz-thesis-1972.pdf#page=40
  - id: visual-150
    resource: https://courses.grainger.illinois.edu/cs440/fa2024/lectures/csp-figs/waltz-thesis-1972.pdf#page=150
  - id: visual-158
    resource: https://courses.grainger.illinois.edu/cs440/fa2024/lectures/csp-figs/waltz-thesis-1972.pdf#page=158
  - id: visual-186
    resource: https://courses.grainger.illinois.edu/cs440/fa2024/lectures/csp-figs/waltz-thesis-1972.pdf#page=186
  - id: visual-230
    resource: https://courses.grainger.illinois.edu/cs440/fa2024/lectures/csp-figs/waltz-thesis-1972.pdf#page=230
  - id: visual-250
    resource: https://courses.grainger.illinois.edu/cs440/fa2024/lectures/csp-figs/waltz-thesis-1972.pdf#page=250
  - id: visual-280
    resource: https://courses.grainger.illinois.edu/cs440/fa2024/lectures/csp-figs/waltz-thesis-1972.pdf#page=280
  - id: visual-350
    resource: https://courses.grainger.illinois.edu/cs440/fa2024/lectures/csp-figs/waltz-thesis-1972.pdf#page=350
---

# Generating Semantic Descriptions From Drawings of Scenes With Shadows

## Findings

- Waltz describes a system for deriving scene structure from drawings of polyhedra. Its descriptions distinguish edge shapes, object groupings, surface orientation, and illumination.[^visual-4]
- The report extends the Huffman–Clowes label system to include illumination and region properties alongside edge geometry and connections.[^visual-12]
- A label at one junction constrains its neighbors because both ends of a shared segment must assign it the same interpretation.[^visual-17]
- Waltz first frames the label-assignment problem as a combinatorial search over pieces whose possible labels depend on the junction type.[^visual-40]
- Local selection rules uniquely label a junction at the scene boundary in the worked example, while many interior junctions still admit multiple labels.[^visual-150]
- Waltz describes propagating the restrictions from a junction until the labels stabilize. The unchanged lists mark a local consistency condition for subsequent steps.[^visual-158]
- The illumination cues can rule out a shadow when an ambiguous region is brighter than its surroundings. A darker region leaves open both shadow and a difference in surface reflectance.[^visual-186]
- The experimental program restores a saved interpretation state when a new junction leaves a segment with an empty candidate list. It marks that junction for treatment outside the ordinary cases.[^visual-230]
- The report uses edge direction as a further constraint. Two differently directed edges identified as parallel to the table can establish the orientation of their common surface.[^visual-250]
- A worked example records a missed support relation between two blocks. It illustrates a limit of reading physical support from the line labels alone.[^visual-280]
- Appendix 5 records additional junction interpretations in drawings. The last printed page catalogs variants for X and T junctions.[^visual-350]

## Edition and coverage

Rosenfeld, Hummel, and Zucker’s reference [13] identifies Waltz’s MIT Technical Report 271. The cover prints the report number and the title page gives November 1972. Physical page 4 says the report reproduces the thesis submitted in September 1972. MIT’s WP-47 and original thesis accessions remain separate source records. [Citing bibliography](https://web.engr.oregonstate.edu/~sinisa/courses/OSU/CS556/literature/RelaxationLabeling.pdf#page=14). [Report cover](https://courses.grainger.illinois.edu/cs440/fa2024/lectures/csp-figs/waltz-thesis-1972.pdf#page=1). [Thesis reproduction statement](https://courses.grainger.illinois.edu/cs440/fa2024/lectures/csp-figs/waltz-thesis-1972.pdf#page=4).

The entire PDF container was checked visually, including its illustrations, references, appendices and ancillary pages. Physical page 351 is a blank verso. The page findings describe the scholarly material. [Byte-identical Bitsavers copy](https://bitsavers.trailing-edge.com/pdf/mit/ai/aim/AITR-271.pdf).

The bibliography has 34 printed entries on physical pages 303–307, numbered 302–306 in the report. 16 have verified destinations. The other 18 entries retain their printed evidence pending authority checks. The printed date for Huffman’s Machine Intelligence contribution is 1970 here and 1971 in the official contents. The report credits Charniak in the Memo 203A entry, agreeing with that original cover. [Printed bibliography](https://courses.grainger.illinois.edu/cs440/fa2024/lectures/csp-figs/waltz-thesis-1972.pdf#page=303).

[^visual-4]: [Report scan, physical page 4](https://courses.grainger.illinois.edu/cs440/fa2024/lectures/csp-figs/waltz-thesis-1972.pdf#page=4).
[^visual-12]: [Report scan, physical page 12](https://courses.grainger.illinois.edu/cs440/fa2024/lectures/csp-figs/waltz-thesis-1972.pdf#page=12).
[^visual-17]: [Report scan, physical page 17](https://courses.grainger.illinois.edu/cs440/fa2024/lectures/csp-figs/waltz-thesis-1972.pdf#page=17).
[^visual-40]: [Report scan, physical page 40](https://courses.grainger.illinois.edu/cs440/fa2024/lectures/csp-figs/waltz-thesis-1972.pdf#page=40).
[^visual-150]: [Report scan, physical page 150](https://courses.grainger.illinois.edu/cs440/fa2024/lectures/csp-figs/waltz-thesis-1972.pdf#page=150).
[^visual-158]: [Report scan, physical page 158](https://courses.grainger.illinois.edu/cs440/fa2024/lectures/csp-figs/waltz-thesis-1972.pdf#page=158).
[^visual-186]: [Report scan, physical page 186](https://courses.grainger.illinois.edu/cs440/fa2024/lectures/csp-figs/waltz-thesis-1972.pdf#page=186).
[^visual-230]: [Report scan, physical page 230](https://courses.grainger.illinois.edu/cs440/fa2024/lectures/csp-figs/waltz-thesis-1972.pdf#page=230).
[^visual-250]: [Report scan, physical page 250](https://courses.grainger.illinois.edu/cs440/fa2024/lectures/csp-figs/waltz-thesis-1972.pdf#page=250).
[^visual-280]: [Report scan, physical page 280](https://courses.grainger.illinois.edu/cs440/fa2024/lectures/csp-figs/waltz-thesis-1972.pdf#page=280).
[^visual-350]: [Report scan, physical page 350](https://courses.grainger.illinois.edu/cs440/fa2024/lectures/csp-figs/waltz-thesis-1972.pdf#page=350).
