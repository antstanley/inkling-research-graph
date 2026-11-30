---
type: document
title: "Bug #317781 “Ext4 data loss” : Bugs : linux package : Ubuntu"
resource: https://bugs.launchpad.net/ubuntu/+source/linux/+bug/317781?comments=all
description: Findings from the retrieved public document.
source_sha256: 9e13e4fe19964aa479af71c9c1eca7dde8fb1422b34eb752fac78a376be64f90
reading_scope: Full extracted publisher body
reviewed_chunks: 32
---

## Extracted text segment 1

- The Kubuntu Jaunty reporter said a power loss left the KTimeTracker configuration file at zero bytes on ext4. [Primary source](https://bugs.launchpad.net/ubuntu/+source/linux/+bug/317781?comments=all)
- In a crash test on a fresh ext4 filesystem, Theodore Ts'o reported that all copied data reached disk when the wait exceeded 65 seconds. [Primary source](https://bugs.launchpad.net/ubuntu/+source/linux/+bug/317781?comments=all)

## Extracted text segment 2

- The bug reporter said the affected partitions were created as ext4 on a new drive. [Primary source](https://bugs.launchpad.net/ubuntu/+source/linux/+bug/317781?comments=all)
- Peter Clifton reported that a crash on kernel 2.6.28-8-generic left several files in his Git repository empty. [Primary source](https://bugs.launchpad.net/ubuntu/+source/linux/+bug/317781?comments=all)

## Extracted text segment 3

- In an ext4 test, the author reported that all five newly created files were empty after a forced reboot at 30 seconds. [Primary source](https://bugs.launchpad.net/ubuntu/+source/linux/+bug/317781?comments=all)
- The test author hypothesized that a crash could occur before the first write to disk for newly created files. [Primary source](https://bugs.launchpad.net/ubuntu/+source/linux/+bug/317781?comments=all)

## Extracted text segment 4

- A Jaunty user reported finding zero-byte files after system lockups on both a partition converted from ext3 and a freshly formatted ext4 partition. [Primary source](https://bugs.launchpad.net/ubuntu/+source/linux/+bug/317781?comments=all)
- Theodore Ts'o explained that applications can use fsync() or fdatasync() to force pending file data to disk. [Primary source](https://bugs.launchpad.net/ubuntu/+source/linux/+bug/317781?comments=all)

## Extracted text segment 5

- According to the source, ext3 commits its journal every five seconds by default. [Primary source](https://bugs.launchpad.net/ubuntu/+source/linux/+bug/317781?comments=all)
- Ext4's delayed allocation postpones assigning disk locations to newly written data blocks. [Primary source](https://bugs.launchpad.net/ubuntu/+source/linux/+bug/317781?comments=all)

## Extracted text segment 6

- The source explains that XFS and ext4 use delayed allocation, which postpones allocating and writing file data blocks. [Primary source](https://bugs.launchpad.net/ubuntu/+source/linux/+bug/317781?comments=all)
- The source describes the ext4 patches as forcing block allocation when an application replaces an existing file. [Primary source](https://bugs.launchpad.net/ubuntu/+source/linux/+bug/317781?comments=all)

## Extracted text segment 7

- Delayed allocation defers both block allocation and the corresponding disk writes. [Primary source](https://bugs.launchpad.net/ubuntu/+source/linux/+bug/317781?comments=all)
- Dustin Kirkland reported two occurrences of the issue on the ext4 filesystem backing his eCryptfs-encrypted home directory. [Primary source](https://bugs.launchpad.net/ubuntu/+source/linux/+bug/317781?comments=all)

## Extracted text segment 8

- Theodore Ts'o explained that ext3 in ordered data mode flushed all dirty blocks at the next journal commit, which occurred every five seconds by default. [Primary source](https://bugs.launchpad.net/ubuntu/+source/linux/+bug/317781?comments=all)
- Olli Salonen reported that his ext4 home partition switched to read-only after a few hours to two days of use on kernel 2.6.28-6. [Primary source](https://bugs.launchpad.net/ubuntu/+source/linux/+bug/317781?comments=all)

## Extracted text segment 9

- Theodore Ts'o explained that the filesystem had switched to read-only mode because the kernel detected corruption. [Primary source](https://bugs.launchpad.net/ubuntu/+source/linux/+bug/317781?comments=all)
- Tom Jaeger explained that a filesystem can persist a replacement file's rename before persisting its contents, undermining atomic replacement. [Primary source](https://bugs.launchpad.net/ubuntu/+source/linux/+bug/317781?comments=all)

## Extracted text segment 10

- The discussion describes delayed allocation as a performance technique used by many modern file systems. [Primary source](https://bugs.launchpad.net/ubuntu/+source/linux/+bug/317781?comments=all)
- Theodore Ts'o proposed a tool modeled on PowerTOP to track application writes and inode activity. [Primary source](https://bugs.launchpad.net/ubuntu/+source/linux/+bug/317781?comments=all)

## Extracted text segment 11

- The discussion proposes a PowerTOP-like tool that measures application writes and inode activity so developers can identify and reduce unnecessary disk activity. [Primary source](https://bugs.launchpad.net/ubuntu/+source/linux/+bug/317781?comments=all)
- The patch commentary says ext4 uses filemap_flush to map blocks and initiate writeback asynchronously. [Primary source](https://bugs.launchpad.net/ubuntu/+source/linux/+bug/317781?comments=all)

## Extracted text segment 12

- On network filesystems, an editor can call fsync before closing a file to detect write failures that may surface after write or close returns. [Primary source](https://bugs.launchpad.net/ubuntu/+source/linux/+bug/317781?comments=all)
- Theodore Ts'o says the patches queued for Linux 2.6.30 force ext4 to write replacement file data to disk before the transaction commits when the replacement uses truncation or rename. [Primary source](https://bugs.launchpad.net/ubuntu/+source/linux/+bug/317781?comments=all)

## Extracted text segment 13

- The source says Linux 2.6.30 flushes replacement file data to disk before committing the transaction when an existing file is replaced through O_TRUNC or a rename. [Primary source](https://bugs.launchpad.net/ubuntu/+source/linux/+bug/317781?comments=all)
- Colin Sindle reported that a failed Subversion update left truncated .entries files and an unusable working copy. [Primary source](https://bugs.launchpad.net/ubuntu/+source/linux/+bug/317781?comments=all)

## Extracted text segment 14

- The ext4 discussion identifies a risk of data loss if power fails after the old file is truncated but before the replacement contents reach disk. [Primary source](https://bugs.launchpad.net/ubuntu/+source/linux/+bug/317781?comments=all)
- A commenter proposes flushing the replacement file's pending data before the rename takes effect on disk. [Primary source](https://bugs.launchpad.net/ubuntu/+source/linux/+bug/317781?comments=all)

## Extracted text segment 15

- A commenter attributed the ext4 crash-consistency issue to delayed-allocation data reaching disk after the journal commit. [Primary source](https://bugs.launchpad.net/ubuntu/+source/linux/+bug/317781?comments=all)
- Daniel Colascione reported that replacing a file by renaming a temporary file without fsync preserved either the old or new contents on ext2, ext3, and UFS with soft updates. [Primary source](https://bugs.launchpad.net/ubuntu/+source/linux/+bug/317781?comments=all)

## Extracted text segment 16

- UFS tracks dependencies among pending filesystem operations in a graph. [Primary source](https://bugs.launchpad.net/ubuntu/+source/linux/+bug/317781?comments=all)
- Theodore Ts'o says ext4's nodelalloc mount option disables delayed allocation and yields behavior similar to ext3 in ordered data mode. [Primary source](https://bugs.launchpad.net/ubuntu/+source/linux/+bug/317781?comments=all)

## Extracted text segment 17

- A commenter reported losing a World of Goo save file after a forced power-off on an Ubuntu 9.04 alpha system using ext4. [Primary source](https://bugs.launchpad.net/ubuntu/+source/linux/+bug/317781?comments=all)
- Theodore Ts'o attributed fsync performance problems in ext3's data=ordered mode to the mode flushing all dirty blocks to disk. [Primary source](https://bugs.launchpad.net/ubuntu/+source/linux/+bug/317781?comments=all)

## Extracted text segment 18

- The discussion explains that delaying writes can save disk I/O when a file is deleted before its pending data is written. [Primary source](https://bugs.launchpad.net/ubuntu/+source/linux/+bug/317781?comments=all)
- A participant identifies a crash window between truncating a file and writing its replacement data, during which a system crash can cause data loss. [Primary source](https://bugs.launchpad.net/ubuntu/+source/linux/+bug/317781?comments=all)

## Extracted text segment 19

- Theodore Ts'o describes ext4 as committing its journal every five seconds while deferring writes of dirty pages that lack allocated blocks. [Primary source](https://bugs.launchpad.net/ubuntu/+source/linux/+bug/317781?comments=all)
- Chris Newman argues that atomic file replacement can defer disk writes as long as the filesystem commits the replacement data before committing the rename. [Primary source](https://bugs.launchpad.net/ubuntu/+source/linux/+bug/317781?comments=all)

## Extracted text segment 20

- The discussion proposes allowing an atomic file replacement to wait until the next flush, with the replacement data committed before the rename. [Primary source](https://bugs.launchpad.net/ubuntu/+source/linux/+bug/317781?comments=all)
- A quoted explanation says that under delayed allocation, the journal commits every five seconds while dirty pages without assigned blocks stay in the page cache. [Primary source](https://bugs.launchpad.net/ubuntu/+source/linux/+bug/317781?comments=all)

## Extracted text segment 21

- Ts'o explains that the Linux 2.6.30 ext4 patches allocate blocks when a file is replaced by rename and make the journal commit wait for the replacement data to be written. [Primary source](https://bugs.launchpad.net/ubuntu/+source/linux/+bug/317781?comments=all)
- Ts'o explains that extending the journal commit interval can increase kernel memory use by keeping disk buffers pinned longer. [Primary source](https://bugs.launchpad.net/ubuntu/+source/linux/+bug/317781?comments=all)

## Extracted text segment 22

- Delaying a journal commit keeps more modified filesystem metadata blocks pinned in memory. [Primary source](https://bugs.launchpad.net/ubuntu/+source/linux/+bug/317781?comments=all)
- The virtual memory subsystem spreads dirty-page writes across several writeback windows to avoid overloading the disk. [Primary source](https://bugs.launchpad.net/ubuntu/+source/linux/+bug/317781?comments=all)

## Extracted text segment 23

- Michel Lind cites the manual to explain that fsync flushes pending changes to the file identified by the descriptor, including writes made through other descriptors. [Primary source](https://bugs.launchpad.net/ubuntu/+source/linux/+bug/317781?comments=all)
- Bogdan Gribincea reported that some MyISAM data files were truncated to zero bytes on a standard Jaunty installation of MySQL 5.0.x. [Primary source](https://bugs.launchpad.net/ubuntu/+source/linux/+bug/317781?comments=all)

## Extracted text segment 24

- Volodymyr M. Lisivka expanded his ext3 and ext4 reliability test suite with additional scenarios and a C implementation. [Primary source](https://bugs.launchpad.net/ubuntu/+source/linux/+bug/317781?comments=all)
- Tom B. reported that ext4 produced zero-length files for every file in test cases 1 and 2. [Primary source](https://bugs.launchpad.net/ubuntu/+source/linux/+bug/317781?comments=all)

## Extracted text segment 25

- The discussion argues that repeated fsync() calls can limit peak filesystem performance for desktop applications. [Primary source](https://bugs.launchpad.net/ubuntu/+source/linux/+bug/317781?comments=all)
- The Jaunty kernel changelog records an ext4 change that automatically allocates delayed blocks when a file is renamed. [Primary source](https://bugs.launchpad.net/ubuntu/+source/linux/+bug/317781?comments=all)

## Extracted text segment 26

- The test report says patched ext4 matched ext3 in data loss. [Primary source](https://bugs.launchpad.net/ubuntu/+source/linux/+bug/317781?comments=all)
- The test report says adding fsync() substantially slowed the test loop. [Primary source](https://bugs.launchpad.net/ubuntu/+source/linux/+bug/317781?comments=all)

## Extracted text segment 27

- Theodore Ts'o says the Jaunty fix protects existing files replaced via rename or truncate and that newly created files can still end up empty after a crash. [Primary source](https://bugs.launchpad.net/ubuntu/+source/linux/+bug/317781?comments=all)
- Jamin W. Collins reports that a kernel panic left an existing Gajim configuration file empty, wiping his IM accounts and preferences. [Primary source](https://bugs.launchpad.net/ubuntu/+source/linux/+bug/317781?comments=all)

## Extracted text segment 28

- Theodore Ts'o says the nodelalloc mount option disables ext4 delayed allocation and can reduce performance and increase file fragmentation. [Primary source](https://bugs.launchpad.net/ubuntu/+source/linux/+bug/317781?comments=all)
- Aryeh Gregor explains that removing the old configuration file before renaming its replacement creates a window in which a crash can leave the application without a configuration file at the expected path. [Primary source](https://bugs.launchpad.net/ubuntu/+source/linux/+bug/317781?comments=all)

## Extracted text segment 29

- The discussion recommends calling fsync before confirming an explicit save so the change is durable if the system crashes. [Primary source](https://bugs.launchpad.net/ubuntu/+source/linux/+bug/317781?comments=all)
- Colascione argues that first-time atomic renames should receive the same consistency guarantees as replacements because a crash can leave a zero-length file where a valid configuration is expected. [Primary source](https://bugs.launchpad.net/ubuntu/+source/linux/+bug/317781?comments=all)

## Extracted text segment 30

- Colascione argues that a crash during a rename that creates a new filename can leave a zero-length file at the destination. [Primary source](https://bugs.launchpad.net/ubuntu/+source/linux/+bug/317781?comments=all)
- Barmasse reported four hard locks without data loss after a fresh Ubuntu 9.04 installation using ext4. [Primary source](https://bugs.launchpad.net/ubuntu/+source/linux/+bug/317781?comments=all)

## Extracted text segment 31

- A Sony Vaio user reported four hard lockups after installing Ubuntu 9.04 with ext4, including two while removing DVD ISO files from the trash. [Primary source](https://bugs.launchpad.net/ubuntu/+source/linux/+bug/317781?comments=all)
- André Barmasse reported that a test on Karmic Koala Alpha 1 with kernel 2.6.30-5-generic completed smoothly after he emptied about 120 GB from the trash. [Primary source](https://bugs.launchpad.net/ubuntu/+source/linux/+bug/317781?comments=all)

## Extracted text segment 32

- The source reports that ext2 could leave files empty after a crash when data and metadata writes were reordered. [Primary source](https://bugs.launchpad.net/ubuntu/+source/linux/+bug/317781?comments=all)
- The source estimates that a fleet of 30,000 Linux servers with an average uptime of 1,000 days would experience about 30 server crashes per day. [Primary source](https://bugs.launchpad.net/ubuntu/+source/linux/+bug/317781?comments=all)
