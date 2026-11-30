---
type: document
title: "Date (Java SE 25 & JDK 25)"
resource: https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/Date.html
description: Findings from the retrieved public document.
source_sha256: 0b2b0e7226a37f4de19caac626540ee209c77714a83b58a03478564e84951831
reading_scope: Full extracted publisher body
reviewed_chunks: 3
---

## Extracted text segment 1

- The Java API documentation defines java.util.Date as representing a single instant with millisecond precision. [Primary source](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/Date.html)
- The getTime method returns the instant represented by a Date as a millisecond offset from midnight GMT on January 1, 1970. [Primary source](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/Date.html)

## Extracted text segment 2

- Java's deprecated Date.parse method defaults to the local time zone when the input omits a zone. [Primary source](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/Date.html)
- Java's Date.equals returns true when the argument is a Date representing the same instant at millisecond precision. [Primary source](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/Date.html)

## Extracted text segment 3

- Date.hashCode computes the bitwise exclusive OR of the upper and lower 32-bit halves of the value returned by getTime(). [Primary source](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/Date.html)
- Date.from truncates sub-millisecond precision when converting an Instant to a Date. [Primary source](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/Date.html)
