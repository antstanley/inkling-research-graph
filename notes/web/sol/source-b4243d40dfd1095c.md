---
type: document
title: "Amazon S3 FAQs - Cloud Object Storage - AWS x facebook linkedin instagram twitch youtube podcasts email California Consumer Privacy Act (CCPA) Opt-Out Icon"
resource: https://aws.amazon.com/s3/faqs/
description: Findings from the retrieved public document.
source_sha256: 1f54a6a3bf50069a36fe5988d134c270d0c9872544976a71059e0ba729e3b52b
reading_scope: Full extracted publisher body
reviewed_chunks: 19
---

## Extracted text segment 1

- Amazon S3 uses Apache Iceberg to store tabular data in table buckets. [Primary source](https://aws.amazon.com/s3/faqs/)
- According to the Amazon S3 FAQ, reads immediately return the latest version of an object after a successful write. [Primary source](https://aws.amazon.com/s3/faqs/)

## Extracted text segment 2

- AWS says S3 Standard replicates data across at least three Availability Zones to protect against the loss of an entire zone. [Primary source](https://aws.amazon.com/s3/faqs/)
- Amazon S3 charges standard rates for each object version that a customer stores or requests. [Primary source](https://aws.amazon.com/s3/faqs/)

## Extracted text segment 3

- S3 Tables uses Apache Iceberg snapshots to maintain table consistency when multiple clients write concurrently. [Primary source](https://aws.amazon.com/s3/faqs/)
- S3 Vectors lets users exclude selected metadata fields from similarity query filters when creating a vector index. [Primary source](https://aws.amazon.com/s3/faqs/)

## Extracted text segment 4

- In ENHANCED vector indexes, S3 Vectors applies metadata filters before searching for similar vectors. [Primary source](https://aws.amazon.com/s3/faqs/)
- S3 Files stages file updates before syncing them to S3 and can combine successive updates to reduce S3 API calls. [Primary source](https://aws.amazon.com/s3/faqs/)

## Extracted text segment 5

- S3 Files treats the S3 bucket as authoritative and synchronizes changes between the bucket and file system with eventual consistency. [Primary source](https://aws.amazon.com/s3/faqs/)
- Amazon S3 Event Notifications can filter events by object name prefix or suffix. [Primary source](https://aws.amazon.com/s3/faqs/)

## Extracted text segment 6

- Amazon S3 bucket access logs can record the request type, the resources named in the request, and when it was processed. [Primary source](https://aws.amazon.com/s3/faqs/)
- Amazon S3 uses S3-managed server-side encryption by default for all new object uploads. [Primary source](https://aws.amazon.com/s3/faqs/)

## Extracted text segment 7

- S3 Access Grants can use directory group membership to determine data permissions through AWS Identity Center. [Primary source](https://aws.amazon.com/s3/faqs/)
- CloudTrail distinguishes the requesting user's identity from the identity of the application accessing data on the user's behalf. [Primary source](https://aws.amazon.com/s3/faqs/)

## Extracted text segment 8

- AWS says Amazon S3 stores redundant copies of data across at least three Availability Zones by default. [Primary source](https://aws.amazon.com/s3/faqs/)
- Amazon S3 Versioning lets users recover an overwritten or deleted object by requesting an older version. [Primary source](https://aws.amazon.com/s3/faqs/)

## Extracted text segment 9

- Amazon S3 Object Lock prevents deletion of an object version during its retention period or until its legal hold is removed. [Primary source](https://aws.amazon.com/s3/faqs/)
- S3 Intelligent-Tiering automatically returns an object to Frequent Access when it is accessed from either Infrequent Access or Archive Instant Access. [Primary source](https://aws.amazon.com/s3/faqs/)

## Extracted text segment 10

- S3 Intelligent-Tiering automatically moves objects between storage tiers based on how often they are accessed. [Primary source](https://aws.amazon.com/s3/faqs/)
- S3 Express One Zone stores objects in one AWS Availability Zone selected by the customer. [Primary source](https://aws.amazon.com/s3/faqs/)

## Extracted text segment 11

- AWS says S3 directory buckets become inactive after at least three months without requests. [Primary source](https://aws.amazon.com/s3/faqs/)
- S3 Express One Zone stores redundant copies of data on multiple devices within one Availability Zone. [Primary source](https://aws.amazon.com/s3/faqs/)

## Extracted text segment 12

- S3 Glacier Instant Retrieval is designed for infrequently accessed data kept for months or years. [Primary source](https://aws.amazon.com/s3/faqs/)
- An S3 Glacier Flexible Retrieval request creates a temporary copy in S3 Standard and preserves the archived object. [Primary source](https://aws.amazon.com/s3/faqs/)

## Extracted text segment 13

- S3 Glacier Deep Archive provides long-term object storage for data accessed once or twice a year, according to AWS. [Primary source](https://aws.amazon.com/s3/faqs/)
- Restoring an object from S3 Glacier Deep Archive creates a temporary copy in S3 Standard and preserves the archived object. [Primary source](https://aws.amazon.com/s3/faqs/)

## Extracted text segment 14

- Amazon S3 Metadata automatically generates metadata for uploaded objects and makes it queryable in read-only tables built on Apache Iceberg. [Primary source](https://aws.amazon.com/s3/faqs/)
- According to AWS, S3 Metadata live inventory tables refresh hourly and list all objects in a bucket. [Primary source](https://aws.amazon.com/s3/faqs/)

## Extracted text segment 15

- An S3 Lifecycle rule uses an object key prefix to determine which objects it applies to. [Primary source](https://aws.amazon.com/s3/faqs/)
- S3 Storage Lens aggregates storage usage and activity metrics daily. [Primary source](https://aws.amazon.com/s3/faqs/)

## Extracted text segment 16

- Amazon Athena runs standard SQL queries directly on data stored in Amazon S3. [Primary source](https://aws.amazon.com/s3/faqs/)
- Amazon S3 Replication automatically copies objects between buckets asynchronously. [Primary source](https://aws.amazon.com/s3/faqs/)

## Extracted text segment 17

- AWS states that the S3 Replication Time Control SLA commits to replicating 99.9% of objects within 15 minutes for each replication region pair in each billing month. [Primary source](https://aws.amazon.com/s3/faqs/)
- S3 Multi-Region Access Points use network congestion and the requesting application's location to route requests over the AWS network to the lowest-latency copy of the data. [Primary source](https://aws.amazon.com/s3/faqs/)

## Extracted text segment 18

- S3 Object Lambda invokes a user-specified Lambda function to process responses to GET, LIST, and HEAD requests made through an Object Lambda Access Point. [Primary source](https://aws.amazon.com/s3/faqs/)
- Mountpoint for Amazon S3 translates local file system operations into REST API calls on S3 objects. [Primary source](https://aws.amazon.com/s3/faqs/)

## Extracted text segment 19

- Mountpoint for Amazon S3 can connect to S3 through gateway VPC endpoints. [Primary source](https://aws.amazon.com/s3/faqs/)
- When Storage Browser uses S3 Access Grants, S3 records the identities of users who access the data in AWS CloudTrail. [Primary source](https://aws.amazon.com/s3/faqs/)
