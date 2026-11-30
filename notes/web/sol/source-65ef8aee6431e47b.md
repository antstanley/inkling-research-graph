---
type: document
title: "PHP :: Bug #70083 :: Use after free with assign by ref to overloaded objects"
resource: https://bugs.php.net/bug.php?id=70083
description: Findings from the retrieved public document.
source_sha256: 3232b46d45d33589389139b331aea5ef9eef9bef605ca87bee5fe8f1a37516bb
reading_scope: Full extracted publisher body
reviewed_chunks: 2
---

## Extracted text segment 1

- The PHP bug report records that the PHP 7.0 development CLI process aborted with SIGABRT. [Primary source](https://bugs.php.net/bug.php?id=70083)
- The reporter's Valgrind output for PHP 5.4.41 records a conditional branch or move that depended on an uninitialized value. [Primary source](https://bugs.php.net/bug.php?id=70083)

## Extracted text segment 2

- The diagnostic log reports an invalid eight-byte read during PHP 5 script execution. [Primary source](https://bugs.php.net/bug.php?id=70083)
- The PHP bug tracker records a fix for bug 70083, a use-after-free involving assignment by reference on overloaded objects. [Primary source](https://bugs.php.net/bug.php?id=70083)
