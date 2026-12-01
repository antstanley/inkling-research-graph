---
type: document
title: "GitHub - CLIUtils/CLI11: CLI11 is a command line parser for C++11 and beyond that provides a rich feature set with a simple and intuitive interface. · GitHub"
resource: https://github.com/CLIUtils/CLI11
description: Findings from the retrieved public document.
source_sha256: 1212085f498abcc7e8c750708ee900afbb8768ce5d1818b8c0ae48a14fba8ad4
reading_scope: Full extracted publisher body
reviewed_chunks: 7
---

## Extracted text segment 1

- CLI11 parses command-line arguments in projects using C++11 or later. [Primary source](https://github.com/CLIUtils/CLI11)
- The CLI11 documentation reports that enabling precompiled mode made files that include CLI11 compile about four times faster in one simple measurement. [Primary source](https://github.com/CLIUtils/CLI11)

## Extracted text segment 2

- CLI11 accepts multiple names for one option or flag and lets callers count occurrences using any of those names. [Primary source](https://github.com/CLIUtils/CLI11)
- CLI11 can read an option’s value from an environment variable when the option is omitted from the command line. [Primary source](https://github.com/CLIUtils/CLI11)

## Extracted text segment 3

- CLI11 runs transforms in reverse order of addition, then runs check and each callbacks in the order they were added. [Primary source](https://github.com/CLIUtils/CLI11)
- CLI11's CheckedTransformer converts recognized keys to their mapped values and accepts inputs that already match a mapped output. [Primary source](https://github.com/CLIUtils/CLI11)

## Extracted text segment 4

- CLI11 validators can target one element by its zero-based index, while a negative index applies the validator to all values. [Primary source](https://github.com/CLIUtils/CLI11)
- CLI11 lets each subcommand define its own options and contain further subcommands without a fixed nesting limit. [Primary source](https://github.com/CLIUtils/CLI11)

## Extracted text segment 5

- The two-argument require_option method sets lower and upper bounds on the number of options or option groups used. [Primary source](https://github.com/CLIUtils/CLI11)
- A subcommand's parse_complete_callback runs when its parsing finishes and can run again if the subcommand is invoked again. [Primary source](https://github.com/CLIUtils/CLI11)

## Extracted text segment 6

- CLI11 checks options in the main application before checking options in a group, so positional arguments in the main application take precedence. [Primary source](https://github.com/CLIUtils/CLI11)
- CLI11 uses TOML as its default configuration format, and its built-in reader also accepts INI files. [Primary source](https://github.com/CLIUtils/CLI11)

## Extracted text segment 7

- CLI11 converts wide command-line arguments to UTF-8 internally on Windows. [Primary source](https://github.com/CLIUtils/CLI11)
- CLI11's AutoTimer prints the elapsed time when the timer object is destroyed. [Primary source](https://github.com/CLIUtils/CLI11)
