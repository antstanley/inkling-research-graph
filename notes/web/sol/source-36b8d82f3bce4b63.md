---
type: document
title: "English"
resource: https://bs2manuals.ts.fujitsu.com/download/manual/959.1
description: Findings from the retrieved public document.
source_sha256: 5dfe1270cfa513194baab1e39f5952d4a581e4457465df9aa9473b38d9e2935c
reading_scope: Full extracted publisher body
reviewed_chunks: 28
---

## Extracted text segment 1

- The Fujitsu manual describes each assembler instruction in the instruction sets of processors supported by BS2000. [Primary source](https://bs2manuals.ts.fujitsu.com/download/manual/959.1)
- The manual explains that the CPU calculates the next sequential instruction address by adding the current instruction's length in bytes to its starting address. [Primary source](https://bs2manuals.ts.fujitsu.com/download/manual/959.1)

## Extracted text segment 2

- The manual describes general-purpose registers as supporting base and index addressing as well as arithmetic operations. [Primary source](https://bs2manuals.ts.fujitsu.com/download/manual/959.1)
- The manual explains that compare instructions record their results in the condition code, which a subsequent instruction can use to select an action. [Primary source](https://bs2manuals.ts.fujitsu.com/download/manual/959.1)

## Extracted text segment 3

- Signed fixed-point binary numbers use the highest-order bit as the sign bit. [Primary source](https://bs2manuals.ts.fujitsu.com/download/manual/959.1)
- The manual specifies that instructions are 2, 4, or 6 bytes long and must start on halfword boundaries in main memory. [Primary source](https://bs2manuals.ts.fujitsu.com/download/manual/959.1)

## Extracted text segment 4

- AH adds a signed 16-bit value from memory to the signed 32-bit value in R1 and stores the sum in R1. [Primary source](https://bs2manuals.ts.fujitsu.com/download/manual/959.1)
- AL and ALR add two unsigned 32-bit values and report any carry beyond bit position 0 through the condition code. [Primary source](https://bs2manuals.ts.fujitsu.com/download/manual/959.1)

## Extracted text segment 5

- BASSM calls a subprogram that can use the caller’s addressing mode or a different one. [Primary source](https://bs2manuals.ts.fujitsu.com/download/manual/959.1)
- BSM saves the current addressing mode, then switches to the specified mode and branches using that mode. [Primary source](https://bs2manuals.ts.fujitsu.com/download/manual/959.1)

## Extracted text segment 6

- The manual states that C and CR compare two signed 32-bit fixed-point values. [Primary source](https://bs2manuals.ts.fujitsu.com/download/manual/959.1)
- The manual states that CLC can compare character fields up to 256 bytes long. [Primary source](https://bs2manuals.ts.fujitsu.com/download/manual/959.1)

## Extracted text segment 7

- CLM uses a four-bit mask to select register bytes for an unsigned comparison with a field in main memory. [Primary source](https://bs2manuals.ts.fujitsu.com/download/manual/959.1)
- CVB converts a packed decimal number to a signed 32-bit fixed-point value and stores it in register R1. [Primary source](https://bs2manuals.ts.fujitsu.com/download/manual/959.1)

## Extracted text segment 8

- The DR and D instructions read a 64-bit dividend from the register pair R1 and R1+1. [Primary source](https://bs2manuals.ts.fujitsu.com/download/manual/959.1)
- The ICM instruction uses a four-bit mask to select which bytes of a general-purpose register receive consecutive bytes from memory. [Primary source](https://bs2manuals.ts.fujitsu.com/download/manual/959.1)

## Extracted text segment 9

- LH loads a 16-bit halfword from memory and sign-extends it to fill the destination register. [Primary source](https://bs2manuals.ts.fujitsu.com/download/manual/959.1)
- LM loads up to 16 adjacent memory words into successive general-purpose registers. [Primary source](https://bs2manuals.ts.fujitsu.com/download/manual/959.1)

## Extracted text segment 10

- The manual specifies that MVC copies 1 to 256 bytes between main memory areas. [Primary source](https://bs2manuals.ts.fujitsu.com/download/manual/959.1)
- When the MVCL destination is longer than the source, MVCL fills the remaining destination bytes with a padding value. [Primary source](https://bs2manuals.ts.fujitsu.com/download/manual/959.1)

## Extracted text segment 11

- PACK converts unpacked decimal data into packed decimal format in the destination field. [Primary source](https://bs2manuals.ts.fujitsu.com/download/manual/959.1)
- The SLR and SL instructions subtract unsigned 32-bit binary numbers. [Primary source](https://bs2manuals.ts.fujitsu.com/download/manual/959.1)

## Extracted text segment 12

- SL and SLR perform unsigned 32-bit subtraction and store the difference in register R1. [Primary source](https://bs2manuals.ts.fujitsu.com/download/manual/959.1)
- SLDL shifts all 64 bits in a register pair to the left and fills the vacated low-order positions with zeros. [Primary source](https://bs2manuals.ts.fujitsu.com/download/manual/959.1)

## Extracted text segment 13

- The SRA instruction preserves the sign bit during a right shift and fills vacated high-order positions with copies of that bit. [Primary source](https://bs2manuals.ts.fujitsu.com/download/manual/959.1)
- The STCK instruction stores the current clock value in a doubleword in main memory. [Primary source](https://bs2manuals.ts.fujitsu.com/download/manual/959.1)

## Extracted text segment 14

- The manual’s STCK example measures elapsed time by subtracting the clock reading taken before an operation from the reading taken afterward. [Primary source](https://bs2manuals.ts.fujitsu.com/download/manual/959.1)
- STCM uses a mask to select bytes from a general-purpose register and stores the selected bytes in consecutive memory locations. [Primary source](https://bs2manuals.ts.fujitsu.com/download/manual/959.1)

## Extracted text segment 15

- The manual specifies that decimal instructions operate on signed base-10 integers of up to 31 digits. [Primary source](https://bs2manuals.ts.fujitsu.com/download/manual/959.1)
- UNPK converts a packed decimal number from the source field to zoned decimal format in the receive field. [Primary source](https://bs2manuals.ts.fujitsu.com/download/manual/959.1)

## Extracted text segment 16

- The manual specifies that a 16-byte packed decimal field can hold up to 31 digits. [Primary source](https://bs2manuals.ts.fujitsu.com/download/manual/959.1)
- The AP instruction adds two packed decimal numbers and stores the result in the first operand. [Primary source](https://bs2manuals.ts.fujitsu.com/download/manual/959.1)

## Extracted text segment 17

- ED and EDMK format decimal numbers with characters such as thousands separators or currency signs and can replace leading zeros with filler. [Primary source](https://bs2manuals.ts.fujitsu.com/download/manual/959.1)
- The MP instruction multiplies two signed packed decimal operands and stores the product in the first operand. [Primary source](https://bs2manuals.ts.fujitsu.com/download/manual/959.1)

## Extracted text segment 18

- The SP instruction subtracts the second packed decimal operand from the first and stores the difference in the first operand. [Primary source](https://bs2manuals.ts.fujitsu.com/download/manual/959.1)
- The manual specifies that SRP uses a rounding digit of 5 for standard commercial rounding after a right shift. [Primary source](https://bs2manuals.ts.fujitsu.com/download/manual/959.1)

## Extracted text segment 19

- The format stores the base-16 exponent as an unsigned 7-bit characteristic with a bias of 64. [Primary source](https://bs2manuals.ts.fujitsu.com/download/manual/959.1)
- During instruction execution, intermediate floating-point results carry one extra hexadecimal digit called the guard digit. [Primary source](https://bs2manuals.ts.fujitsu.com/download/manual/959.1)

## Extracted text segment 20

- The manual states that normalized floating-point addition replaces the first operand with the normalized sum. [Primary source](https://bs2manuals.ts.fujitsu.com/download/manual/959.1)
- The manual states that floating-point normalization proceeds one hexadecimal digit at a time, so a normalized number may have up to three leading zero bits. [Primary source](https://bs2manuals.ts.fujitsu.com/download/manual/959.1)

## Extracted text segment 21

- The floating-point divide instructions store the normalized quotient in the first operand and preserve the condition code. [Primary source](https://bs2manuals.ts.fujitsu.com/download/manual/959.1)
- HER and HDR halve the value in floating-point register R2 and store the normalized result in R1. [Primary source](https://bs2manuals.ts.fujitsu.com/download/manual/959.1)

## Extracted text segment 22

- LRER rounds a long floating-point operand to short format, while LRDR rounds an extended operand to long format. Both store the result in R1 and preserve the condition code. [Primary source](https://bs2manuals.ts.fujitsu.com/download/manual/959.1)
- SER, SE, SDR, SD and SXR replace the first operand with the normalized difference and set the condition code according to that result. [Primary source](https://bs2manuals.ts.fujitsu.com/download/manual/959.1)

## Extracted text segment 23

- Unnormalized floating-point subtraction aligns the operands by shifting the mantissa of the operand with the smaller characteristic to the right. [Primary source](https://bs2manuals.ts.fujitsu.com/download/manual/959.1)
- In ESA access-register mode, address translation uses access registers to reach addresses in data spaces. [Primary source](https://bs2manuals.ts.fujitsu.com/download/manual/959.1)

## Extracted text segment 24

- The manual states that LAM loads as many as 16 consecutive memory words into consecutive access registers. [Primary source](https://bs2manuals.ts.fujitsu.com/download/manual/959.1)
- The manual describes SAR as copying the value in general-purpose register R2 to access register R1. [Primary source](https://bs2manuals.ts.fujitsu.com/download/manual/959.1)

## Extracted text segment 25

- The assembler translates extended branch mnemonics into BC or BCR instructions and sets the corresponding branch mask. [Primary source](https://bs2manuals.ts.fujitsu.com/download/manual/959.1)
- The manual specifies that both reads and writes of shared data require a lock to prevent inconsistencies from competing writes. [Primary source](https://bs2manuals.ts.fujitsu.com/download/manual/959.1)

## Extracted text segment 26

- The reservation example assumes a 64-bit vector with one bit per element. A set bit marks its element as reserved. [Primary source](https://bs2manuals.ts.fujitsu.com/download/manual/959.1)
- The source describes a reader-writer lock that blocks new readers while a writer waits for the current readers to release their locks. [Primary source](https://bs2manuals.ts.fujitsu.com/download/manual/959.1)

## Extracted text segment 27

- The manual's main-memory section covers alignment at halfword, word, and doubleword boundaries. [Primary source](https://bs2manuals.ts.fujitsu.com/download/manual/959.1)
- The appendix covers how multiprocessor systems access shared data. [Primary source](https://bs2manuals.ts.fujitsu.com/download/manual/959.1)

## Extracted text segment 28

- The source lists setting and resetting as lock operations. [Primary source](https://bs2manuals.ts.fujitsu.com/download/manual/959.1)
- The source also covers querying locks. [Primary source](https://bs2manuals.ts.fujitsu.com/download/manual/959.1)
