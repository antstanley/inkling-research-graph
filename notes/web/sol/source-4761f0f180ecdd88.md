---
type: document
title: "pkgutil — Package extension utility — Python 3.15.2 documentation"
resource: https://docs.python.org/3/library/pkgutil.html
description: Findings from the retrieved public document.
source_sha256: 41557456aebe5f1987721e2efce901100b4c43714ba1f0636561118834bf8ae8
reading_scope: Full extracted publisher body
reviewed_chunks: 1
---

- pkgutil.extend_path lets one logical Python package span multiple directories by adding matching subdirectories from sys.path to the package search path. [Primary source](https://docs.python.org/3/library/pkgutil.html)
- pkgutil.walk_packages imports packages during recursive discovery so it can read their __path__ attributes and locate submodules. [Primary source](https://docs.python.org/3/library/pkgutil.html)
