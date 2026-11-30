---
type: document
title: "Events that trigger workflows - GitHub Docs"
resource: https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows
description: Findings from the retrieved public document.
source_sha256: bd8d965c5858f171962b1c62a1ae2d81cdb4bebbf4f3d99b80d9cd2d6f726731
reading_scope: Full extracted publisher body
reviewed_chunks: 5
---

## Extracted text segment 1

- For events with multiple activity types, GitHub Actions can run a workflow only for the selected types. [Primary source](https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows)
- GitHub Actions uses the same issue_comment event for comments on issues and pull requests. [Primary source](https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows)

## Extracted text segment 2

- The GitHub Actions merge_group event triggers a workflow when a pull request enters the merge queue. [Primary source](https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows)
- The GitHub Actions status_changed activity type triggers workflows for issue status changes, including automatic changes. [Primary source](https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows)

## Extracted text segment 3

- When a GitHub Actions pull request workflow uses both branch and path filters, the target branch and changed files must satisfy their respective filters. [Primary source](https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows)
- GitHub Actions runs pull_request_target workflows in the context of the base repository’s default branch. [Primary source](https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows)

## Extracted text segment 4

- A GitHub Actions workflow configured with both branch and path filters runs only when both conditions are met. [Primary source](https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows)
- GitHub's documentation specifies five minutes as the shortest interval for scheduled workflows. [Primary source](https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows)

## Extracted text segment 5

- GitHub Actions runs workflows configured for the status event when a Git commit's status changes. [Primary source](https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows)
- A GitHub Actions workflow invoked through workflow_call receives the calling workflow's event payload. [Primary source](https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows)
