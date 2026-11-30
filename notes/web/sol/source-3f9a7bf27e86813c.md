---
type: document
title: "Dependency caching reference - GitHub Docs"
resource: https://docs.github.com/en/actions/reference/workflows-and-actions/dependency-caching
description: Findings from the retrieved public document.
source_sha256: 6b1ea4777c4ae8a7aa5ffdf193705b314bd0fd244b023d3c0f2afbb8692d8a9c
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- When several caches partially match a restore key, GitHub Actions restores the most recently created match. [Primary source](https://docs.github.com/en/actions/reference/workflows-and-actions/dependency-caching)
- A cache created by a pull request workflow is scoped to the pull request's merge ref and can be restored by reruns of that same pull request. [Primary source](https://docs.github.com/en/actions/reference/workflows-and-actions/dependency-caching)

## Extracted text segment 2

- GitHub Actions uses scoped cache tokens to enforce the cache permissions configured for each job. [Primary source](https://docs.github.com/en/actions/reference/workflows-and-actions/dependency-caching)
- According to GitHub, the default Actions cache storage limit is 10 GB per repository. [Primary source](https://docs.github.com/en/actions/reference/workflows-and-actions/dependency-caching)
