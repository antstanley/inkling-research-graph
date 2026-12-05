---
type: document
title: "Math (Java SE 25 & JDK 25)"
resource: https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/lang/Math.html
description: Findings from the retrieved public document.
source_sha256: a309f7cc199dc4b7fa15d319dab436e68c606f96ac7a8ab48b51d5ccfddb3002
reading_scope: Full extracted publisher body
reviewed_chunks: 7
---

## Extracted text segment 1

- The Java Math specification allows a worst-case error of one or two ulps for certain floating-point methods. [Primary source](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/lang/Math.html)
- Java Math.fma adds the third argument to the exact product of the first two, then rounds the sum once to the nearest value of the return type. [Primary source](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/lang/Math.html)

## Extracted text segment 2

- The API specifies that the tangent result must be within 1.25 ulps of the exact value. [Primary source](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/lang/Math.html)
- IEEEremainder uses the nearest integer to the exact quotient and chooses the even integer when two candidates are equally close. [Primary source](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/lang/Math.html)

## Extracted text segment 3

- The rint method rounds to the nearest integer-valued double and chooses the even integer when two are equally close. [Primary source](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/lang/Math.html)
- The API specifies that atan2 must return a result within two units in the last place of the exact value. [Primary source](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/lang/Math.html)

## Extracted text segment 4

- Java's divideExact throws an ArithmeticException when the divisor is zero or the quotient exceeds the range of the return type. [Primary source](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/lang/Math.html)
- Java's floorDiv rounds the quotient toward negative infinity. [Primary source](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/lang/Math.html)

## Extracted text segment 5

- The documentation describes ceilDiv as rounding the quotient toward positive infinity. [Primary source](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/lang/Math.html)
- The documentation states that ceilMod returns either zero or a value with the opposite sign from the divisor. [Primary source](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/lang/Math.html)

## Extracted text segment 6

- The double fma method adds the third argument to the exact product of the first two, then rounds the sum once to the nearest double, breaking ties toward even. [Primary source](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/lang/Math.html)
- The documentation specifies that hypot computes the square root of the sum of two squares while avoiding intermediate overflow and underflow. [Primary source](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/lang/Math.html)

## Extracted text segment 7

- The float and double overloads of nextUp return the next representable value toward positive infinity for finite inputs. [Primary source](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/lang/Math.html)
- The unsignedMultiplyExact overloads multiply their operands as unsigned integers and throw ArithmeticException if the product exceeds the unsigned range of the return type. [Primary source](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/lang/Math.html)
