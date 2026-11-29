---
type: Document
title: Academic citation crawl
---

# Academic citation crawl

The crawler records OpenAlex work metadata and outgoing citations in SQLite. The article seeds start at depth 1. Each citation adds one hop, and work IDs and aliases are deduplicated. The default lookup limit is depth 128. A fetched work may expose children beyond the lookup limit, so the frontier can contain depth 129 even if every eligible work has been looked up.

Start a new local queue from the repository root.

```sh
python3 crawl/citations.py seed 2510.12872 2604.03143 \
  --evidence https://eriskii.net/research/inkling-ikv
python3 crawl/citations.py run --max-depth 128
python3 crawl/citations.py status
```

Run the same command to resume. Lookups retry after network errors, rate limits and service errors. HTTP 404 and 410 become unavailable. Supply `OPENALEX_API_KEY` if your access requires authentication. A run can stop with pending work when a request fails or when retry timestamps are in the future. Inspect `status` for the remaining frontier.

The singleton runner starts at most four requests per second. The batch loop sends one request at a time and stops on an HTTP error, including a rate limit or exhausted daily budget. Both check that the database volume has at least 512 MiB free before requesting more data. See the [OpenAlex authentication and rate limit reference](https://help.openalex.org/api/authentication/).

For anonymous traffic, OpenAlex reports the remaining daily credits and reset delay in the `X-RateLimit-Remaining` and `X-RateLimit-Reset` response headers. A daily-budget `429` has reason `daily_budget` and resets at midnight UTC. Wait the supplied reset time before resuming. Other rate limits can have a much shorter `Retry-After`. [OpenAlex error handling](https://help.openalex.org/api/errors/)

The singleton runner records a `429` restart time automatically. After an external batch receives a rate limit, save the server's retry deadline with `record-rate-limit --until UTC_TIME --scope batch --reason TEXT --evidence URL`. The deadline must include a time zone. It survives restore and prevents new batch plans until that time.

OpenAlex reported zero remaining daily credits on November 29, 2026. This checkpoint records a pause for batch and individual OpenAlex lookups until November 30 at 00:00 UTC.

## Batch imports

Fetch up to 100 indexed works or DOIs at a time. The loop uses anonymous OpenAlex URLs. It associates DOI results with the requested DOI through either the canonical DOI or a linked edition, such as an arXiv preprint. Omitted or ambiguous IDs remain available to the singleton `run` command.

```sh
batch_file=$(mktemp)
for kind in doi openalex; do
  while batch_url=$(python3 crawl/citations.py batch-url --max-depth 128 --kind "$kind") &&
    [ -n "$batch_url" ]; do
    curl -L --fail --max-time 30 -o "$batch_file" "$batch_url" || break 2
    python3 crawl/citations.py import-batch "$batch_file" --evidence "$batch_url" || break 2
    sleep 1
  done
done
rm -f "$batch_file"
python3 crawl/citations.py status
```

When working with an already-fetched, complete OpenAlex work response, use `import-record ARXIV_ID FILE` or `import-record OPENALEX_ID FILE`. The result must contain its canonical OpenAlex ID and `referenced_works`.

`batch-url --batches 4` emits up to four disjoint batches, one URL per line. Fetch them within the service's rate limit and import each response independently. A malformed batch leaves the previous queue state intact.

`mark-unavailable ID --http-status 404` records an independently verified OpenAlex 404. Use 410 for a permanently removed record.

## Import the source bibliographies

```sh
python3 crawl/citations.py import-graph graph/citations.tsv
```

The command also reads the ordered gzip parts listed in [the graph manifest](../graph/citations/manifest.json) when the standalone TSV has been packed.

The import walks the source graph from the article and its two project repositories, using their shortest observed paths. DOI, arXiv and OpenAlex references enter the work queue. It preserves source rows without those identifiers, including title-only citations, in `graph_edges`. It also reads the `resource` field from existing paper notes, records their paths in `note_links` and marks those work records summarized. A reviewed paper can still be awaiting a metadata lookup. The original source citation and OpenAlex evidence are retained independently.

The web referral handoff added 601 evidence rows from 61 public source documents. It used the source depths and locators in the web checkpoint. Of these referrals, 570 now point to 543 academic identifiers, including 431 new queued identifiers and 56 new aliases resolved from the local index. The remaining 31 retain their source locators in `graph_edges`. [Web checkpoint](https://github.com/antstanley/inkling-research-graph/commit/0ef4a8a77da508e836d461c1aa66f4cca2c3a156) [Web link manifest](../webcrawl/extracted/links/manifest.json)

## Evidence and reading progress

- `seeds` records the source that links each starting work.
- `works` stores each lookup, its shortest observed depth, retry time, canonical ID when resolved, fetched metadata, and review progress.
- `citations` connects citing and cited IDs. Its `source_id` joins `sources` to identify the exact metadata endpoint that reported the edge.
- `citation_evidence` identifies each citing–cited pair's evidence as `source_document` or `secondary_index`. A pair can carry both.
- `work_evidence` links fetched records to the source endpoints that supplied their metadata.
- `work_flags` records observed metadata disagreements, retaining the conflicting record and the primary-source evidence.
- `skipped_in_batch` records IDs omitted in batch responses for which an individual lookup is still useful.
- `graph_edges` stores each source reference as captured, with its bibliography locator and the shortest observed citing-source depth. References in [the exclusion log](excluded-citations.tsv) carry the `suppressed` state and do not supply traversal edges.
- `note_links` connects note paths and their source resources to database work IDs.

The OpenAlex graph reflects the index's coverage. The crawl retains identifiers, titles, years, citation lists and available publication locations from the metadata responses. Check the primary source before using those fields in a paper summary. When an indexed record conflicts with the primary source, record the discrepancy with `flag ID --evidence URL --reason TEXT`. For example, OpenAlex work `W3210904070` returned a different title from the one attached to the same arXiv DOI. [Primary arXiv record](https://arxiv.org/abs/2110.14168)

The flagged OpenAlex records `W3033529678` and `W3210904070` are unread. The independently reviewed papers each have a separate source record. [Linformer v3 review](../notes/expanded/source-bca5e18d5b96f148ba9e0a99d8422f203c1f7d2c1c979633ff558957bf428f2c.md) [Training Verifiers to Solve Math Word Problems v2 review](../notes/expanded/source-2d1526ed7779dfe063f512fa80714c4bc9f5ce173734f8dfb8187ecf3b5cbd1a.md)

OpenAlex returned `W4385327683` as “Autonomous Tester Agent Benchmark” for the DOI of “WebArena: A Realistic Web Environment for Building Autonomous Agents.” The DOI resolves to the independently reviewed WebArena source record in this crawl. The flagged OpenAlex work retains its original metadata and citation evidence. An explicit DOI binding to a primary-source record survives automatic OpenAlex imports. [WebArena v1](https://arxiv.org/abs/2307.13854v1) [MetaGPT bibliography](https://arxiv.org/html/2308.00352v7#bib.bib75) [AgentTuning bibliography, page 11](https://aclanthology.org/2024.findings-acl.181.pdf#page=11)

The [verified bibliographies](verified-bibliographies.tsv) retain 1,184 references linked to primary sources. Each row records the citing edition and gives its bibliography anchor, footnote page, PDF page, or author-upload locator. The table includes reconstructed identifiers, corrected physical PDF locators, and 70 matching entries at additional KVComm edition locators. Import these source resolutions with `python3 crawl/citations.py import-graph crawl/verified-bibliographies.tsv`. A `source-…` target links to an exact edition registered in the ledger as `source_only`.

The Generative Agents v2 bibliography prints the Riedl and Young title and authors alongside pages 58–70 and DOI `10.1007/11550617_5`. Springer identifies the Riedl and Young chapter as `10.1007/11550617_24`, pp. 278–291, and assigns the printed DOI to a Traum et al. chapter, pp. 52–64. The crawl resolves the citation to `W1561555069` through the verified DOI and suppresses the two raw DOI links originating from the HTML reference and the PDF extraction. [Generative Agents v2 bibliography](https://arxiv.org/html/2304.03442v2#bib.bib87) [Riedl and Young chapter](https://link.springer.com/chapter/10.1007/11550617_24) [Traum et al. chapter](https://link.springer.com/chapter/10.1007/11550617_5)

Three independent bibliographies establish source evidence for the Traum et al. chapter `W1497503445` through citing works at depth 4. Its shortest supported depth is 5. Removing the incorrect path revised 76 stored identifier depths, including the chapter and its DOI alias. [IVA 2008 bibliography, reference 2](https://link.springer.com/chapter/10.1007/978-3-540-85483-8_12#ref-CR2) [EMA bibliography, page 21](https://www.stacymarsella.org/publications/pdf/EMA_Dynamics.pdf#page=21) [AAAI proceedings bibliography, page 8](https://cdn.aaai.org/AAAI/2006/AAAI06-293.pdf#page=8)

Reference 10 in *Angles Don’t Lie* gives the title and sole author of REINFORCE++ arXiv v1. The ledger links those citations to the pinned v1 source and retains the broader unversioned index association with `W6884962196`. DataCite registers that work’s ResearchGate DOI as version 3 of the ResearchGate series. The unversioned arXiv DOI reports version 9 with the same four authors as the ResearchGate registration. The v9 abstract page includes “Advantage” in the title, and the v9 PDF title omits that word. Exact equivalence between the two later deposits remains unresolved. [Proceedings bibliography, page 11](https://www.proceedings.com/content/085/085713-2914open.pdf#page=11) [Citing arXiv bibliography](https://arxiv.org/html/2506.02281v1#bib.bib10) [REINFORCE++ v1](https://arxiv.org/abs/2501.03262v1) [REINFORCE++ v9 abstract](https://arxiv.org/abs/2501.03262v9) [REINFORCE++ v9 PDF](https://arxiv.org/pdf/2501.03262v9) [ResearchGate DOI registration](https://api.datacite.org/dois/10.13140/rg.2.2.15090.62409/3) [arXiv DOI registration](https://api.datacite.org/dois/10.48550/arXiv.2501.03262)

*LongBench* cites the eight-author, Liang-led v1 of arXiv `2304.13343`. Subsequent arXiv editions put Wang first and change the title. Springer’s 2026 SCM chapter `W7117975211` has its own DOI and author list. The bibliography points to the pinned v1 and the index retains the Springer record. [LongBench bibliography, page 11](https://aclanthology.org/2024.acl-long.172.pdf#page=11) [SCM preprint v1](https://arxiv.org/abs/2304.13343v1) [SCM preprint v4](https://arxiv.org/abs/2304.13343v4) [Springer SCM chapter](https://link.springer.com/chapter/10.1007/978-981-95-4158-4_12)

Reference 7 in *SADA* gives the title and author list of the June 2024 Δ-DiT preprint, arXiv `2406.01125v1`. The 2026 IJCV article `W7161640808` has its own DOI and a different title. The bibliography points to the pinned preprint and the index retains the IJCV record. [SADA bibliography, reference 7](https://arxiv.org/html/2507.17135v1#bib.bib7) [Δ-DiT preprint v1](https://arxiv.org/abs/2406.01125v1) [IJCV article](https://link.springer.com/article/10.1007/s11263-026-02871-7)

The EMNLP bibliography for `W4404781952` cites arXiv `2308.10410` with the year 2024 and ten authors. The title and authors match the arXiv v3 and v4 abstract pages and the unversioned DataCite registration. Both later PDFs use the title *Evaluating Large Language Models on Wikipedia-Style Survey Generation*. The bibliography resolves to the arXiv work, with the exact revision still unresolved. [EMNLP bibliography, page 6](https://aclanthology.org/2024.emnlp-main.924.pdf#page=6) [arXiv v3 abstract](https://arxiv.org/abs/2308.10410v3) [arXiv v3 PDF](https://arxiv.org/pdf/2308.10410v3#page=1) [arXiv v4 abstract](https://arxiv.org/abs/2308.10410v4) [arXiv v4 PDF](https://arxiv.org/pdf/2308.10410v4#page=1) [DataCite registration](https://api.datacite.org/dois/10.48550/arXiv.2308.10410)

*Voyager* and three other bibliographies cite the 2020 DreamCoder preprint with Catherine Wong and Lucas Morales. The arXiv DOI resolves to its sole revision, `2006.08381v1`, in this crawl. The 2023 Royal Society article `W3034789704` gives Lionel Wong and Lore Anaya Pozo in those byline positions and retains its separate journal DOI and original OpenAlex lookup evidence. [Voyager bibliography, reference 45](https://arxiv.org/html/2305.16291v2#bib.bib45) [DreamCoder preprint](https://arxiv.org/abs/2006.08381v1) [Journal article](https://pubmed.ncbi.nlm.nih.gov/37271169/)

The *Llama 2* bibliography identifies Solaiman et al.’s 2023 arXiv work `2306.05949`. Both June 2023 versions match the reference, so the citation resolves to the work without choosing a revision. arXiv lists the two 2024 revisions as withdrawn and gives a different author list for them. Oxford University Press registers its handbook chapter separately. [Llama 2 bibliography](https://arxiv.org/html/2307.09288v2#bib.bib106) [arXiv v1](https://arxiv.org/abs/2306.05949v1) [arXiv v2](https://arxiv.org/abs/2306.05949v2) [arXiv withdrawal](https://arxiv.org/abs/2306.05949v4) [Oxford Handbook chapter](https://academic.oup.com/edited-volume/59908/chapter-abstract/544536706)

RetGen (`W4206890427`) keeps its AAAI proceedings DOI `10.1609/aaai.v36i10.21429` and links to the completed content-order review. The ledger retains both extraction records for the byte-identical PDF and marks the earlier partial extraction superseded. [Authoritative PDF](https://cdn.aaai.org/ojs/21429/21429-13-25442-1-2-20220628.pdf) [RetGen review](../notes/expanded/source-fe6e2075e6b29db072195e2adb00f3ca32ca279a19ebacbb8028b3611eb8b36c.md)

The *Model Tells You Where to Merge* bibliography prints the DOI of the December 2023 KIVI ResearchGate edition `W4391591383`. DataCite confirms the title and eight authors. The review of that edition covers the abstract. The independently reviewed 2024 ICML KIVI work `W6966825443` retains its own record. [Citing bibliography](https://arxiv.org/html/2407.08454v2#bib.bib40) [2023 DOI registration](https://api.datacite.org/dois/10.13140/rg.2.2.28167.37282) [2024 ICML publication](https://proceedings.mlr.press/v235/liu24bz.html)

The *Survey of vector database management systems* retains the VLDB Journal DOI on `W4400641571`. Its bibliography export preserves all 145 numbered references from PDF pages 22–25, including 24 project URLs, plus an earlier merged evidence row. The checkpoint retains the full review of the DOI-bearing author-hosted copy. [Author-hosted publication, bibliography](https://dbgroup.cs.tsinghua.edu.cn/ligl/papers/vldbj2024-vectordb.pdf#page=22) [Vector database survey review](../notes/expanded/W4400641571.md) [Bibliography export](../notes/expanded/citations.tsv)

Reference 13 links to the FLANN repository. The checkpoint preserves the locator and the URL string extracted with PDF ligatures, alongside the verified ASCII URL. [Survey reference 13, page 22](https://dbgroup.cs.tsinghua.edu.cn/ligl/papers/vldbj2024-vectordb.pdf#page=22) [FLANN repository](https://github.com/flann-lib/flann)

Reference 39 in *Cartridges* gives the title *Serving Models, Fast and Slow* and the bare arXiv identifier `2502.14617`. The title identifies v1. Revisions v2 and v3 use *SageServe*. The author’s publication record gives `10.1145/3771576` for the 24-page 2025 PACM article, and the SIGMETRICS table of contents links `10.1145/3801489.3806875` for the 2026 abstract. The DOI Handle for indexed `W4416927406` confirms that `10.1145/3820171.3806875` is registered. Its relationship to the other publications remains unresolved. [Cartridges bibliography](https://arxiv.org/html/2506.06266v3#bib.bib39) [Original preprint](https://arxiv.org/abs/2502.14617v1) [Revised preprint](https://arxiv.org/abs/2502.14617v3) [Author publication record](https://kjain1810.github.io/publications/) [SIGMETRICS abstracts](https://www.sigmetrics.org/opentoc/sigmetrics26toc.html) [DOI Handle](https://doi.org/api/handles/10.1145/3820171.3806875)

*Evaluating Large Language Models Trained on Code* cites GPT-Neo’s unversioned GitHub repository. DataCite classifies the corresponding Zenodo concept DOI `10.5281/zenodo.5297714` on `W3212496002` as `SoftwareSourceCode`. The concept lists releases `5297715` and `5551208`. At this checkpoint, Zenodo’s concept API returned `5551208` with version and GitHub tag `v1.1.1`. The `5297715` record reports version `1.0` and separately links GitHub tag `v1.1`. The academic ledger records the software classification and assigns review of the cited repository to the web lane. [Citing bibliography](https://arxiv.org/html/2107.03374v2#bib.bib18) [GPT-Neo repository](https://github.com/EleutherAI/gpt-neo) [DataCite concept record](https://api.datacite.org/dois/10.5281/zenodo.5297714) [Zenodo concept API](https://zenodo.org/api/records/5297714) [Earlier release](https://zenodo.org/records/5297715) [Later release](https://zenodo.org/records/5551208)

The inference survey’s reference 167 names the three-author 2023 version of Shao et al.’s pruning preprint, `2310.09499v1`. *CacheGen* reference 120 names the three-author 2024 revision, `v2`. Revisions v3 and v4 have six authors. The separate ICASSP publication `W4392904185` retains its own DOI and unread state. [Inference survey reference 167](https://arxiv.org/html/2404.14294v3#bib.bib167) [CacheGen reference 120](https://arxiv.org/html/2310.07240v6#bib.bib120) [arXiv v1](https://arxiv.org/abs/2310.09499v1) [arXiv v2](https://arxiv.org/abs/2310.09499v2) [ICASSP record](https://api.crossref.org/works/10.1109/icassp48485.2024.10445737)

The repaired inference survey export retains 313 numbered references. The explicit identifiers in 171 entries match their numbered references in the primary HTML, and all 313 entries retain their locators in the checkpoint. Reference 166 names Sun et al.’s pruning paper, reference 167 names Shao et al.’s preprint, and reference 186 names Zhang et al.’s *Dynamic Sparse No Training*. The earlier merged export row used reference 186’s label for text from reference 166 onward. Both the valid Sun citation and the corrected reference 186 are retained. [Survey bibliography, PDF page 33](https://arxiv.org/pdf/2404.14294v3#page=33) [Sun reference 166](https://arxiv.org/html/2404.14294v3#bib.bib166) [Zhang reference 186](https://arxiv.org/html/2404.14294v3#bib.bib186) [ICLR publication](https://proceedings.iclr.cc/paper_files/paper/2024/hash/0147d967a5db3b8dde08d2a327b24568-Abstract-Conference.html)

The ICSE paper *Impact of Code Language Models on Automated Program Repair* (`W4384304728`) cites its replication repository in reference 62. The paper’s depth of 3 places the repository at depth 4 through this citation. The ledger retains the published PDF’s page 13 locator and links the paper’s canonical DOI record to its complete review. [ICSE bibliography, reference 62](https://www.cs.purdue.edu/homes/lintan/publications/clm-icse23.pdf#page=13) [Replication repository](https://github.com/lin-tan/clm) [Paper review](../notes/expanded/W4384304728.md)

*CacheGen* reference 42 explicitly cites version 1 of *Evaluation Metrics For Language Models*. The CMU KiltHub record lists `10.1184/R1/6605324.v1` and PDF file `12095765`. The PDF matches the repository’s MD5. Its byline uses Stanley Chen and Ronald Rosenfeld, while the repository lists Stanley F Chen and Roni Rosenfeld. `W6903428514` retains the unversioned repository DOI as its indexed identity and the exact version DOI as the cited locator. [CacheGen reference 42](https://arxiv.org/html/2310.07240v6#bib.bib42) [Repository version record](https://api.figshare.com/v2/articles/6605324/versions/1) [Exact PDF](https://ndownloader.figshare.com/files/12095765)

The NAACL 2024 paper *GPTScore* (`W4401043863`) links its code repository in footnote 1. The paper’s depth of 3 places the repository at depth 4 through this route. The canonical record points to the nine-chunk review of the same 21-page PDF extracted in content order. The superseded extraction retains its 12-chunk plan and nine checked chunks. [NAACL publication](https://aclanthology.org/2024.naacl-long.365/) [PDF footnote 1](https://aclanthology.org/2024.naacl-long.365.pdf#page=1) [Project repository](https://github.com/jinlanfu/GPTScore) [Full review](../notes/expanded/source-b909dfd11a7c3c8590b98dbc160bb10f32648088b34460b93189c32ad953990f.md)

The ledger verifies 21 complete DOI citations from five TACL papers, an arXiv preprint, and a NeurIPS proceedings paper. Each target matches a depth-three indexed work. Eighteen exact DOI aliases were added alongside three existing resolutions. The earlier fragment identifiers and source rows remain in the ledger. [RAG domain adaptation bibliography](https://aclanthology.org/2023.tacl-1.1.pdf#page=14) [Dialogue response selection bibliography](https://arxiv.org/pdf/2110.06612v3#page=10) [Lifelong ICL bibliography](https://proceedings.neurips.cc/paper_files/paper/2024/file/1cc8db5884a7474b4771762b6f0c8ee1-Paper-Datasets_and_Benchmarks_Track.pdf#page=15)

Eight DOI citations in *Scaling Laws of RoPE-based Extrapolation* v2 now point to physical PDF pages 10–15. PIQA appears on page 10 and WinoGrande on page 14. The exact arXiv PDF contains 26 physical pages. The ledger preserves the older DOI strings and page markers as suppressed evidence and resolves the correct targets against AAAI and ACL records. [Physical bibliography](https://arxiv.org/pdf/2310.05209v2#page=10) [ArXiv HTML bibliography](https://arxiv.org/html/2310.05209v2#bib.bib4) [PIQA registration](https://api.crossref.org/works/10.1609/aaai.v34i05.6239) [WinoGrande registration](https://api.crossref.org/works/10.1609/aaai.v34i05.6399)

The TACL bibliography on RAG domain adaptation gives both arXiv identifiers and proceedings DOIs for four works. `1906.05416`, `1910.12840`, and `2010.06028` each have a single arXiv revision. The full Shakeri et al. byline on page 16 matches the arXiv and EMNLP PDFs. The citation to `2004.14503` retains its arXiv family because v1 and v2 have the printed title and author list, and the DataCite record still gives 2020 for version 3. Its v1 PDF is staged as a separately identified edition. Four retrieval entries retain the pinned v1 PDF checksums. [TACL bibliography, pages 14–16](https://aclanthology.org/2023.tacl-1.1.pdf#page=14) [Shakeri et al. arXiv PDF](https://arxiv.org/pdf/2010.06028v1) [Shakeri et al. EMNLP PDF](https://aclanthology.org/2020.emnlp-main.439.pdf) [Ma et al. DataCite record](https://api.datacite.org/dois/10.48550/arXiv.2004.14503)

The *Lifelong ICL* bibliography prints the WAMA proceedings DOI `10.1145/3121264.3121266` and the separate Zurich deposit DOI `10.5167/uzh-139426` for the Grano et al. paper. Crossref and DataCite match the title and six authors. The coauthor-upload landing page gives the proceedings DOI, and its manuscript text includes a placeholder DOI and the dataset URL. The ledger links the proceedings record `W2741764761` to that distinct manuscript at depth 4, followed by the dataset at depth 5. The publisher and coauthor-upload PDF links returned HTTP 403. [NeurIPS bibliography, page 14](https://proceedings.neurips.cc/paper_files/paper/2024/file/1cc8db5884a7474b4771762b6f0c8ee1-Paper-Datasets_and_Benchmarks_Track.pdf#page=14) [Proceedings registration](https://api.crossref.org/works/10.1145/3121264.3121266) [Zurich deposit registration](https://api.datacite.org/dois/10.5167/uzh-139426) [Coauthor manuscript](https://www.researchgate.net/publication/318317595_Android_Apps_and_User_Feedback_A_Dataset_for_Software_Evolution_and_Quality_Improvement) [Dataset repository](https://github.com/sealuzh/user_quality)

Four arXiv citations resolve to their works with the exact revisions still open. The 2020 *Retrieval-Augmented Generation* paper gives HNSW’s bare arXiv ID and the IEEE volume and pages. Its reference prints 2016, and the IEEE issue is dated 2020. The ledger keeps the arXiv work and IEEE publication distinct. The cited *Dynamic Neural Turing Machine* title matches the v1 PDF and the v2 abstract. The v2 PDF uses *Continuous and Discrete Addressing Schemes*. Both PDFs remain separately pinned alongside the HNSW, Zhong et al., and MLQA editions staged for reading. [HNSW bibliography, page 13](https://proceedings.neurips.cc/paper/2020/file/6b493230205f780e1bc26945df7481e5-Paper.pdf#page=13) [HNSW IEEE registration](https://api.crossref.org/works/10.1109/TPAMI.2018.2889473) [AAAI bibliography, page 8](https://ojs.aaai.org/index.php/AAAI/article/download/29722/31239#page=8) [Dynamic Neural Turing Machine v2 abstract](https://arxiv.org/abs/1607.00036v2) [Dynamic Neural Turing Machine v2 PDF](https://arxiv.org/pdf/1607.00036v2) [Toolformer bibliography, page 13](https://arxiv.org/pdf/2302.04761v1#page=13)

The *Retrieval-Augmented Generation* bibliography identifies PALM v1 by its five-author byline and Thorne and Vlachos’s v1 by its earlier title. The TACL RAG adaptation paper gives PAQ’s arXiv identifier and its separate journal DOI, and cites the sole *Beyond Goldfish Memory* revision. Seven *Many-Shot In-Context Learning* references include four single-revision arXiv works and three works whose precise revision remains open. The checkpoint preserves the exact PDF hashes for these and the other staged editions. [PALM citation, page 10](https://proceedings.neurips.cc/paper/2020/file/6b493230205f780e1bc26945df7481e5-Paper.pdf#page=10) [Thorne and Vlachos citation, page 15](https://proceedings.neurips.cc/paper/2020/file/6b493230205f780e1bc26945df7481e5-Paper.pdf#page=15) [PAQ citation, page 15](https://aclanthology.org/2023.tacl-1.1.pdf#page=15) [PAQ journal publication](https://aclanthology.org/2021.tacl-1.65/) [Many-Shot bibliography, pages 11–15](https://www.proceedings.com/content/079/079017-2447open.pdf#page=11)

Four *CoDec* v2 references retain both their physical PDF pages and their HTML bibliography anchors. The PDF has 27 pages. The ledger keeps the old extracted markers 37–39 as suppressed evidence and corrects the original arXiv citation pairs to pages 25–27. Four additional *ShadowKV* references are verified on physical pages 12–13. The two single-revision works are pinned to v1, and the other two remain at the work level. [CoDec physical bibliography](https://arxiv.org/pdf/2505.17694v2#page=25) [CoDec HTML bibliography](https://arxiv.org/html/2505.17694v2#bib.bib19) [ShadowKV bibliography](https://arxiv.org/pdf/2410.21465v3#page=12)

The AAAI RAG benchmarking bibliography identifies Bian et al.’s v2 by its title and byline and Li et al.’s v1 by its earlier title and five-author byline. The *Search-in-the-Chain* title matches v3 and v6, so its exact cited revision remains open. The NeurIPS memory paper cites the sole *ChapterBreak* revision and three version-ambiguous arXiv works. Eight exact PDF files are staged for reading. [AAAI bibliography, pages 8–9](https://ojs.aaai.org/index.php/AAAI/article/download/29728/31250#page=8) [Bian et al. v2](https://arxiv.org/abs/2305.04812v2) [Li et al. v1](https://arxiv.org/abs/2305.05862v1) [Memory bibliography, pages 11–13](https://proceedings.neurips.cc/paper_files/paper/2023/file/ebd82705f44793b6f9ade5a669d0f0bf-Paper-Conference.pdf#page=11)

The *Lifelong ICL* bibliography identifies v1 of Shi et al.’s continual learning survey by its seven-author byline. Revisions v2 and v3 add Zifeng Wang and Sayna Ebrahimi. Five other bare arXiv citations from *Lifelong ICL* and *MoBA* remain at the work level. Six staged PDFs retain their pinned revisions and checksums. [Survey citation, page 20](https://proceedings.neurips.cc/paper_files/paper/2024/file/1cc8db5884a7474b4771762b6f0c8ee1-Paper-Datasets_and_Benchmarks_Track.pdf#page=20) [Survey v1](https://arxiv.org/abs/2404.16789v1) [Survey v2](https://arxiv.org/abs/2404.16789v2) [MoBA bibliography, pages 11–14](https://proceedings.neurips.cc/paper_files/paper/2025/file/19eae75beed66321d62272e794a9c2ac-Paper-Conference.pdf#page=11)

Both arXiv versions of KVComm and the NeurIPS proceedings list Yichen Jiang first for the survey. The author-supplied BibTeX gives the title, five authors, and year. The August 2025 author preprint with the same title lists Peng Ye first and has a longer author list. OpenAlex clusters that preprint with the August 2026 release. The crawl retains both identifiers and the discrepancy while the exact cited edition remains unresolved. [KVComm v1 reference 17](https://arxiv.org/html/2510.12872v1#bib.bib17) [KVComm v2 reference 19](https://arxiv.org/html/2510.12872v2#bib.bib19) [Proceedings, page 12](https://papers.nips.cc/paper_files/paper/2025/file/1a074a28c3a6f2056562d00649ae6416-Paper-Conference.pdf#page=12) [August 2025 preprint](https://doi.org/10.13140/rg.2.2.24421.26087) [August 2026 release](https://doi.org/10.20944/preprints202608.2069.v1)

A fetched record stays `unread` until someone reviews its source. Record a read or a published summary with `mark ID read --evidence URL` or `mark ID summarized --evidence NOTE_PATH`.

## Transfer

Create a consistent, independently resumable copy with `python3 crawl/citations.py snapshot PATH`. Add `--compact` to keep the supported bibliographic fields and deduplicated graph evidence while dropping older duplicated response fields from the copy. Pass `--db PATH` before a command to use the copied state.

For a portable sharded checkpoint, install `zstd` and run:

```sh
python3 crawl/citations.py checkpoint crawl/checkpoint
python3 crawl/citations.py restore crawl/checkpoint/manifest.json crawl/restored.sqlite
python3 crawl/citations.py --db crawl/restored.sqlite status
```

Each part is an independently compressed SQLite byte range with a content-addressed filename. The ordered manifest gives each part's compressed and raw sizes and SHA-256, plus the original database checksum and crawl counts. Repeated publications reuse any unchanged parts. Before compression, publication applies the public referral policy to historical URL fields and strips tracking parameters while retaining permitted source locators and citation anchors. Restore checks the part checksums, database integrity, foreign keys, and reported counts before creating the destination.

The published [checkpoint manifest](checkpoint/manifest.json) records 96,825 fetched works, 3,775,744 distinct citing/cited identifier pairs, 940 summarized fetched records, and 23 identifiers unavailable in OpenAlex. The 1,043,955 queued identifiers span depths 3 through 8, with 78 at depth 3 and 6,021 at depth 4. Previously fetched metadata maps to depths through 6. The source crosswalk retains 343,825 historical rows, and `citation_evidence` records 8,880 source-document evidence rows for identifier pairs. Every identifier pending in the previous checkpoint is present in this one.

This checkpoint captures 948 complete full-text reviews of 945 distinct works, comprising 6,496 reviewed chunks and 57,004,391 normalized source characters. The public checkpoint retains full-review findings, source hashes and chunk state. The reader can rehydrate pending excerpts from pinned source files.

The [primary-text retrieval log](primary-text-retrieval.tsv) records 113 retrieved PDFs, their page counts and checksums.
