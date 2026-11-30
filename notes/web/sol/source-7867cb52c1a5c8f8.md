---
type: document
title: "Clang-Format Style Options - Clang Contents Menu Expand Light mode Dark mode Auto light/dark mode"
resource: https://clang.llvm.org/docs/ClangFormatStyleOptions.html
description: Findings from the retrieved public document.
source_sha256: 2cfa0fb330e1bfbc010d8856cb4457bca3f9abe80301c8fdc2276a18e1699d4d
reading_scope: Full extracted publisher body
reviewed_chunks: 12
---

## Extracted text segment 1

- The Clang-Format Style Options reference documents formatting settings available in LibFormat and ClangFormat. [Primary source](https://clang.llvm.org/docs/ClangFormatStyleOptions.html)
- In a clang-format configuration file, language-specific sections take precedence over the default section for the options they set. [Primary source](https://clang.llvm.org/docs/ClangFormatStyleOptions.html)

## Extracted text segment 2

- The clang-format option AlignConsecutiveMacros controls how consecutive macro definitions are aligned. [Primary source](https://clang.llvm.org/docs/ClangFormatStyleOptions.html)
- AlignConsecutiveTableGenDefinitionColons aligns the colons that introduce parent classes in consecutive TableGen definitions. [Primary source](https://clang.llvm.org/docs/ClangFormatStyleOptions.html)

## Extracted text segment 3

- Clang-format's AlignOperands setting can horizontally align the operands of binary and ternary expressions that span multiple lines. [Primary source](https://clang.llvm.org/docs/ClangFormatStyleOptions.html)
- Clang-format's AllowAllArgumentsOnNextLine setting lets all arguments move together to the next line when a function call or braced initializer list is too long for one line. [Primary source](https://clang.llvm.org/docs/ClangFormatStyleOptions.html)

## Extracted text segment 4

- When enabled, clang-format's BinPackLongBracedList overrides BinPackArguments for braced initializer lists with at least 20 items. [Primary source](https://clang.llvm.org/docs/ClangFormatStyleOptions.html)
- Clang-format uses ContinuationIndentWidth to indent braced initializer lists when BracedInitializerIndentWidth is unset or negative. [Primary source](https://clang.llvm.org/docs/ClangFormatStyleOptions.html)

## Extracted text segment 5

- The Whitesmiths brace style indents braces and aligns the enclosed code with them. [Primary source](https://clang.llvm.org/docs/ClangFormatStyleOptions.html)
- MinChainLength sets the minimum number of operands a binary operation chain must contain for its formatting rule to apply. [Primary source](https://clang.llvm.org/docs/ClangFormatStyleOptions.html)

## Extracted text segment 6

- Setting clang-format’s ColumnLimit to zero disables the column limit. [Primary source](https://clang.llvm.org/docs/ClangFormatStyleOptions.html)
- With FixNamespaceComments enabled, clang-format adds missing namespace end comments and corrects invalid ones for namespaces that exceed the ShortNamespaceLines threshold. [Primary source](https://clang.llvm.org/docs/ClangFormatStyleOptions.html)

## Extracted text segment 7

- Clang-format uses IndentWidth to set the number of columns per indentation level. [Primary source](https://clang.llvm.org/docs/ClangFormatStyleOptions.html)
- Clang-format's InsertNewlineAtEOF option adds a final newline when the file lacks one. [Primary source](https://clang.llvm.org/docs/ClangFormatStyleOptions.html)

## Extracted text segment 8

- clang-format assigns Java imports to the group with the longest matching prefix. [Primary source](https://clang.llvm.org/docs/ClangFormatStyleOptions.html)
- clang-format expands configured macros during parsing to determine how to interpret and format their arguments. [Primary source](https://clang.llvm.org/docs/ClangFormatStyleOptions.html)

## Extracted text segment 9

- Clang-format uses PPIndentWidth to set preprocessor indentation in columns and falls back to IndentWidth when PPIndentWidth is set to -1. [Primary source](https://clang.llvm.org/docs/ClangFormatStyleOptions.html)
- RawStringFormats gives a matching raw string delimiter priority over a matching enclosing function name when choosing the language for formatting. [Primary source](https://clang.llvm.org/docs/ClangFormatStyleOptions.html)

## Extracted text segment 10

- In clang-format, the MultipleParentheses setting replaces repeated layers of parentheses with a single pair. [Primary source](https://clang.llvm.org/docs/ClangFormatStyleOptions.html)
- The SortIncludes Natural option compares digit runs in include paths by numeric value. [Primary source](https://clang.llvm.org/docs/ClangFormatStyleOptions.html)

## Extracted text segment 11

- Enabling clang-format’s SpaceBeforeJsonColon inserts a space before JSON colons. [Primary source](https://clang.llvm.org/docs/ClangFormatStyleOptions.html)
- Clang-format’s SpacesBeforeTrailingComments sets the number of spaces before trailing line comments. [Primary source](https://clang.llvm.org/docs/ClangFormatStyleOptions.html)

## Extracted text segment 12

- Clang-format's StatementMacros option identifies macros that the formatter should treat as complete statements. [Primary source](https://clang.llvm.org/docs/ClangFormatStyleOptions.html)
- Clang-format's VerilogBreakBetweenInstancePorts option places each port of a Verilog module instance on a separate line. [Primary source](https://clang.llvm.org/docs/ClangFormatStyleOptions.html)
