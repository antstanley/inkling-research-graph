---
type: document
title: "Workflow syntax for GitHub Actions - GitHub Docs"
resource: https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax
description: Findings from the retrieved public document.
source_sha256: 7b6f92eb3cb8deec6c5e6085c0cb7e725a5cdab43b2881d4f6e78066d9f6bf4e
reading_scope: Full extracted publisher body
reviewed_chunks: 11
---

## Extracted text segment 1

- A GitHub Actions workflow automates one or more jobs and is configured in a YAML file. [Primary source](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax)
- When a GitHub Actions workflow applies both branch and path filters to a pull request event, both filters must match for the workflow to run. [Primary source](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax)

## Extracted text segment 2

- GitHub Actions runs scheduled workflows from the latest commit on the repository's default branch. [Primary source](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax)
- All downstream jobs in the calling workflow can access outputs from the reusable workflow. [Primary source](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax)

## Extracted text segment 3

- GitHub Actions applies workflow_run branch patterns in order, so a later positive match can include a branch that an earlier negative match excluded. [Primary source](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax)
- For manually triggered GitHub Actions workflows, Boolean inputs retain their type in the inputs context. [Primary source](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax)

## Extracted text segment 4

- GitHub Actions gives a step-level environment variable precedence over job-level and workflow-level variables with the same name while the step runs. [Primary source](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax)
- According to the documentation, a GitHub Actions concurrency group configured with queue mode max can hold up to 100 pending jobs or workflow runs. [Primary source](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax)

## Extracted text segment 5

- GitHub Actions workflow jobs run concurrently by default. [Primary source](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax)
- Each job on a GitHub-hosted runner starts in a fresh instance of its configured runner image. [Primary source](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax)

## Extracted text segment 6

- When a GitHub Actions job targets both a runner group and labels, an eligible runner must belong to the group and match the labels. [Primary source](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax)
- GitHub’s documentation states that the max queue setting allows up to 100 pending jobs or workflow runs per concurrency group. [Primary source](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax)

## Extracted text segment 7

- GitHub Actions workflows in the same repository can use distinct concurrency group names to prevent runs in one workflow from canceling runs in another. [Primary source](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax)
- The GitHub Actions documentation specifies a 1 MB output limit per job and a 50 MB combined output limit per workflow run. [Primary source](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax)

## Extracted text segment 8

- A self-repository action reference resolves to the repository containing the running workflow or action, at its current commit. [Primary source](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax)
- Each GitHub Actions run step starts a fresh shell process, and all command lines within the step share that shell. [Primary source](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax)

## Extracted text segment 9

- In GitHub Actions, a wait-all step pauses the job until every active background step finishes. [Primary source](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax)
- A multidimensional GitHub Actions matrix runs one job for each combination of its variable values. [Primary source](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax)

## Extracted text segment 10

- GitHub Actions processes matrix include entries after exclusions, so an include entry can restore a previously excluded combination. [Primary source](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax)
- The GitHub Actions runner creates a Docker network and manages the lifecycle of a job's service containers. [Primary source](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax)

## Extracted text segment 11

- A GitHub Actions job can pass a map of inputs to a reusable workflow using the with key. [Primary source](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax)
- GitHub Actions path filters match the entire file path relative to the repository root. [Primary source](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax)
