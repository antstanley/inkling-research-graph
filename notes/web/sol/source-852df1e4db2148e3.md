---
type: document
title: "Agent Instructions"
resource: https://agpt.co/docs/llms-full.txt
description: Findings from the retrieved public document.
source_sha256: 7d9c6bfdc446bb64a1e4258cfa906ed9ed5f176b08b6c7c062ce4c34b8ded408
reading_scope: Full extracted publisher body
reviewed_chunks: 74
---

## Extracted text segment 1

- AutoGPT represents an agent as an automated workflow designed to perform specific tasks. [Primary source](https://agpt.co/docs/llms-full.txt)
- Each AutoGPT installation ships with a catalog of the language models its code supports. [Primary source](https://agpt.co/docs/llms-full.txt)

## Extracted text segment 2

- AutoPilot can execute individual supported blocks independently of a complete agent workflow. [Primary source](https://agpt.co/docs/llms-full.txt)
- During an agent run, data passes from one block’s output pin to another block’s input pin through their connection. [Primary source](https://agpt.co/docs/llms-full.txt)

## Extracted text segment 3

- AutoGPT templates stay tied to the agent graph version from which they were created. [Primary source](https://agpt.co/docs/llms-full.txt)
- AutoGPT can estimate a usage-based charge before a block runs and reconcile it against actual usage afterward. [Primary source](https://agpt.co/docs/llms-full.txt)

## Extracted text segment 4

- The documentation says Otto and Expert messages draw from daily and weekly chat allowances based on the AI model cost of answering each message. [Primary source](https://agpt.co/docs/llms-full.txt)
- The documentation says each account can run up to 25 instances of the same workflow concurrently by default, with additional runs queued until capacity opens. [Primary source](https://agpt.co/docs/llms-full.txt)

## Extracted text segment 5

- A workflow queues a downstream block once its required inputs pass validation using upstream outputs and configured values. [Primary source](https://agpt.co/docs/llms-full.txt)
- According to the Platform documentation, an emailed sign-in code expires after 10 minutes, can be used once, and works only in the browser that initiated sign-in. [Primary source](https://agpt.co/docs/llms-full.txt)

## Extracted text segment 6

- Blocks can run in any order when they are independent. A block that depends on another block’s output waits for that output. [Primary source](https://agpt.co/docs/llms-full.txt)
- During execution, the workflow shows data moving from an output pin to an input pin as a coloured bead. [Primary source](https://agpt.co/docs/llms-full.txt)

## Extracted text segment 7

- Docker Compose applies database migrations before publishing the skills catalog, making the Skills Hub and expert roster available on first startup. [Primary source](https://agpt.co/docs/llms-full.txt)
- The upgrade recreates the RabbitMQ container, clearing queued work such as pending workflow runs and emails. [Primary source](https://agpt.co/docs/llms-full.txt)

## Extracted text segment 8

- The platform moved from a bundled Supabase authentication stack to a built-in authentication service. [Primary source](https://agpt.co/docs/llms-full.txt)
- The backend verifies login tokens with signing keys retrieved from the frontend. [Primary source](https://agpt.co/docs/llms-full.txt)

## Extracted text segment 9

- The AutoGPT Platform Docker image bundles the frontend and backend in a single container with supporting services. [Primary source](https://agpt.co/docs/llms-full.txt)
- The source reports that test installations used about 5–6 GiB of memory during startup and steady-state health checks. [Primary source](https://agpt.co/docs/llms-full.txt)

## Extracted text segment 10

- Signup starts open to let the first administrator register. A populated allowlist limits new registrations, and existing users can still sign in after signup closes. [Primary source](https://agpt.co/docs/llms-full.txt)
- The appliance runs its browser-facing nginx and Next.js processes under Unix identities separate from those used by backend services. [Primary source](https://agpt.co/docs/llms-full.txt)

## Extracted text segment 11

- The AutoGPT cold backup stops the appliance before archiving its shared service state. [Primary source](https://agpt.co/docs/llms-full.txt)
- Restoring into a fresh named volume preserves the original volume for recovery. [Primary source](https://agpt.co/docs/llms-full.txt)

## Extracted text segment 12

- The restore validation checks the recovered layout with application services stopped and network access disabled. [Primary source](https://agpt.co/docs/llms-full.txt)
- Rollback pairs the prior container image with a fresh volume restored from its matching pre-upgrade backup. [Primary source](https://agpt.co/docs/llms-full.txt)

## Extracted text segment 13

- The release installer deploys the published AutoGPT Platform appliance in a single Docker container. [Primary source](https://agpt.co/docs/llms-full.txt)
- The installer checks the appliance metadata and pins the downloaded image to its digest. [Primary source](https://agpt.co/docs/llms-full.txt)

## Extracted text segment 14

- AutoGPT uses PostgreSQL 15 with the pgvector extension as its database. [Primary source](https://agpt.co/docs/llms-full.txt)
- AutoGPT uses Redis for caching, distributed locking, rate limiting, and streaming agent output to browsers. [Primary source](https://agpt.co/docs/llms-full.txt)

## Extracted text segment 15

- The AutoGPT backend uses the visitor IP from a signed token sent by the frontend to apply per-IP limits to signed-out store searches. [Primary source](https://agpt.co/docs/llms-full.txt)
- The self-hosting guide calls for separate frontend and backend hostnames because both services use routes under the API path. [Primary source](https://agpt.co/docs/llms-full.txt)

## Extracted text segment 16

- The documentation says AutoGPT deletes account sign-in history after 90 days by default and allows retention to be configured from 1 to 3650 days. [Primary source](https://agpt.co/docs/llms-full.txt)
- The guide explains how to build a simple question-answering agent in AutoGPT's visual builder. [Primary source](https://agpt.co/docs/llms-full.txt)

## Extracted text segment 17

- AutoGPT represents an agent's behavior as a graph of connected, reusable blocks. [Primary source](https://agpt.co/docs/llms-full.txt)
- The guide's Wikipedia summary block test uses a mock response to exercise the block's logic without contacting Wikipedia. [Primary source](https://agpt.co/docs/llms-full.txt)

## Extracted text segment 18

- The backend executor automatically supplies credentials to blocks at runtime. [Primary source](https://agpt.co/docs/llms-full.txt)
- Webhook-triggered blocks let agents respond to events from third-party services in real time. [Primary source](https://agpt.co/docs/llms-full.txt)

## Extracted text segment 19

- The AutoGPT block test runner can temporarily substitute mock functions for selected methods and verify the block’s output against the expected result. [Primary source](https://agpt.co/docs/llms-full.txt)
- The AutoGPT HTTP request wrapper helps prevent server-side request forgery by resolving hostnames and checking the resulting IP addresses. [Primary source](https://agpt.co/docs/llms-full.txt)

## Extracted text segment 20

- The example search block exposes two outputs: a list of results and the number of results in that list. [Primary source](https://agpt.co/docs/llms-full.txt)
- The guide describes how AutoGPT connects to Google Gemini models through OpenRouter. [Primary source](https://agpt.co/docs/llms-full.txt)

## Extracted text segment 21

- AutoGPT connects to Google Gemini models through OpenRouter. [Primary source](https://agpt.co/docs/llms-full.txt)
- AutoGPT supports Ollama integration exclusively on self-hosted deployments. [Primary source](https://agpt.co/docs/llms-full.txt)

## Extracted text segment 22

- AutoPilot reads the model backend’s active context window at runtime and compacts the conversation to fit. [Primary source](https://agpt.co/docs/llms-full.txt)
- The documentation specifies that replacement marketplace embedding models must produce 1,536-dimensional vectors to match the database schema. [Primary source](https://agpt.co/docs/llms-full.txt)

## Extracted text segment 23

- The source reports that Ollama can take 5–15 seconds to load an 8-billion-parameter model into RAM on the first CPU request. [Primary source](https://agpt.co/docs/llms-full.txt)
- The nightly skill-learning feature is disabled by default and can be enabled for selected cohorts through a feature flag. [Primary source](https://agpt.co/docs/llms-full.txt)

## Extracted text segment 24

- The registry stores all files before replacing the entire package in a single database transaction. [Primary source](https://agpt.co/docs/llms-full.txt)
- AutoGPT Cloud and self-hosted AutoGPT instances expose the same REST API for managing agents. [Primary source](https://agpt.co/docs/llms-full.txt)

## Extracted text segment 25

- AutoGPT represents an agent as a graph whose nodes are blocks and whose links connect block outputs to other blocks’ inputs. [Primary source](https://agpt.co/docs/llms-full.txt)
- Retrying an AutoGPT run creation request with the same idempotency key returns the original run. [Primary source](https://agpt.co/docs/llms-full.txt)

## Extracted text segment 26

- The AutoGPT API quickstart demonstrates a sample agent that generates a greeting from a supplied name. [Primary source](https://agpt.co/docs/llms-full.txt)
- The quickstart shows the run for Ada completing with the greeting Hello, Ada! [Primary source](https://agpt.co/docs/llms-full.txt)

## Extracted text segment 27

- AutoGPT Cloud and self-hosted AutoGPT use the same API. [Primary source](https://agpt.co/docs/llms-full.txt)
- AutoGPT represents the values for each named run output as a list. [Primary source](https://agpt.co/docs/llms-full.txt)

## Extracted text segment 28

- AutoGPT Cloud and self-hosted instances use the same API endpoints, request formats, and response formats. [Primary source](https://agpt.co/docs/llms-full.txt)
- Each AutoGPT instance publishes an OpenAPI specification and an interactive explorer for the API version it runs. [Primary source](https://agpt.co/docs/llms-full.txt)

## Extracted text segment 29

- Each AutoGPT API request runs in a single organization determined by the API key’s original organization. [Primary source](https://agpt.co/docs/llms-full.txt)
- AutoGPT acknowledges an agent run with HTTP 202 before execution begins, and the run proceeds asynchronously. [Primary source](https://agpt.co/docs/llms-full.txt)

## Extracted text segment 30

- Marking a workflow input as Advanced makes it optional even when it has no default value. [Primary source](https://agpt.co/docs/llms-full.txt)
- The AutoGPT run API returns each named output as a list because a workflow can produce that output multiple times in one run. [Primary source](https://agpt.co/docs/llms-full.txt)

## Extracted text segment 31

- The AutoGPT API and visual builder use the same graph JSON format, so agents created in either can be opened in the other. [Primary source](https://agpt.co/docs/llms-full.txt)
- An AutoGPT graph's input and output blocks determine what the graph accepts and returns. [Primary source](https://agpt.co/docs/llms-full.txt)

## Extracted text segment 32

- AutoGPT pauses a run at a human review block until someone reviews the block’s data. [Primary source](https://agpt.co/docs/llms-full.txt)
- AutoGPT’s API documentation says rate-limit windows reset at fixed clock boundaries. [Primary source](https://agpt.co/docs/llms-full.txt)

## Extracted text segment 33

- Once the API records a run, retrying the same request with the same idempotency key returns that run and prevents a duplicate. [Primary source](https://agpt.co/docs/llms-full.txt)
- AutoGPT’s MCP server exposes only the tools permitted by the connected client’s key. [Primary source](https://agpt.co/docs/llms-full.txt)

## Extracted text segment 34

- The MCP quickstart script finds and runs the sample agent by name, then prints its outputs. [Primary source](https://agpt.co/docs/llms-full.txt)
- The AutoGPT API v2 reference is generated from OpenAPI 3.1 and organizes endpoint documentation by area. [Primary source](https://agpt.co/docs/llms-full.txt)

## Extracted text segment 35

- Each AutoGPT instance serves the OpenAPI specification for the API version it runs. [Primary source](https://agpt.co/docs/llms-full.txt)
- AutoGPT Platform supports using OAuth 2.0 for API access, single sign-on, or both together. [Primary source](https://agpt.co/docs/llms-full.txt)

## Extracted text segment 36

- The platform uses a single schema-validated catalog to define LLM models, track per-model costs, and configure AutoPilot routing. [Primary source](https://agpt.co/docs/llms-full.txt)
- Catalog routing settings apply only to the managed cloud deployment. Self-hosted installations resolve model selection through the feature flag and then environment variables. [Primary source](https://agpt.co/docs/llms-full.txt)

## Extracted text segment 37

- Disabling a model in the managed cloud catalog removes it from block pickers. [Primary source](https://agpt.co/docs/llms-full.txt)
- The architecture document specifies a lifetime limit of eight turns per request tree, including the root turn. [Primary source](https://agpt.co/docs/llms-full.txt)

## Extracted text segment 38

- When Redis is unavailable, the system refuses child turns and lets the user’s root turn proceed. [Primary source](https://agpt.co/docs/llms-full.txt)
- The tree ledger tracks LLM spending, while graph execution is charged to the user’s wallet and the expert’s weekly budget. [Primary source](https://agpt.co/docs/llms-full.txt)

## Extracted text segment 39

- The source reports that listing what a child agent could commit to raised the number of correct verdicts from 9 to 15 out of 18 in an internal evaluation. [Primary source](https://agpt.co/docs/llms-full.txt)
- Local PC execution is an opt-in preview. A companion on the selected computer initiates an outbound connection to the AutoGPT deployment. [Primary source](https://agpt.co/docs/llms-full.txt)

## Extracted text segment 40

- Otto’s onboarding plan presents the first three tasks in order and identifies the Expert assigned to each. [Primary source](https://agpt.co/docs/llms-full.txt)
- When an Expert is created for a specific task, the task is passed directly to the Expert’s own chat. [Primary source](https://agpt.co/docs/llms-full.txt)

## Extracted text segment 41

- Otto uses the user's onboarding answer to select Experts and plan the user's first week. [Primary source](https://agpt.co/docs/llms-full.txt)
- The Hire and start button hires the suggested Expert and starts the requested task in that Expert's own chat. [Primary source](https://agpt.co/docs/llms-full.txt)

## Extracted text segment 42

- An Expert’s Overview tab compares conversations, workflow runs, and outputs with the prior 30 days. [Primary source](https://agpt.co/docs/llms-full.txt)
- When an Otto reply reaches the usage limit, it pauses and saves its progress so the user can resume it when the budget resets. [Primary source](https://agpt.co/docs/llms-full.txt)

## Extracted text segment 43

- The release notes state that a retried chat turn is billed once, for the attempt that succeeds. [Primary source](https://agpt.co/docs/llms-full.txt)
- Scheduled workflow runs use the account selected when the schedule was created. [Primary source](https://agpt.co/docs/llms-full.txt)

## Extracted text segment 44

- Workspace folders support nesting, and the URL preserves the open folder when users reload the page or share the link. [Primary source](https://agpt.co/docs/llms-full.txt)
- Experts can read files uploaded by users, while writing, renaming, and deleting files are limited to each Expert’s own conversations. [Primary source](https://agpt.co/docs/llms-full.txt)

## Extracted text segment 45

- Visitors can view an Expert’s full profile before signing in. [Primary source](https://agpt.co/docs/llms-full.txt)
- An Expert’s routines are disabled by default and run on a schedule once enabled. [Primary source](https://agpt.co/docs/llms-full.txt)

## Extracted text segment 46

- Otto groups tool activity into a sequence in chat, with a live status, service icon, and expandable result card for each step. [Primary source](https://agpt.co/docs/llms-full.txt)
- AutoGPT uses a central catalog to track pricing, availability, and routing for its models. [Primary source](https://agpt.co/docs/llms-full.txt)

## Extracted text segment 47

- Self-hosted AutoGPT deployments can use any OpenAI-compatible endpoint for transcription. [Primary source](https://agpt.co/docs/llms-full.txt)
- Otto checks actual workflow runs before reporting that a workflow build succeeded. [Primary source](https://agpt.co/docs/llms-full.txt)

## Extracted text segment 48

- AutoPilot retains the full action history when a task resumes in a later session. [Primary source](https://agpt.co/docs/llms-full.txt)
- AutoPilot lets users schedule agent runs directly from chat using cron. [Primary source](https://agpt.co/docs/llms-full.txt)

## Extracted text segment 49

- AutoGPT v0.6.53 converts imported workflows from n8n, Make.com, and Zapier into AutoGPT agents. [Primary source](https://agpt.co/docs/llms-full.txt)
- AutoGPT v0.6.53 adds a dry-run mode that simulates an entire agent run without triggering real-world actions. [Primary source](https://agpt.co/docs/llms-full.txt)

## Extracted text segment 50

- AutoPilot can run automatic tests on agents it builds. [Primary source](https://agpt.co/docs/llms-full.txt)
- The release notes report a 34% reduction in the token cost of AutoPilot tool schemas. [Primary source](https://agpt.co/docs/llms-full.txt)

## Extracted text segment 51

- Workspace downloads use buffering to prevent large files from being truncated. [Primary source](https://agpt.co/docs/llms-full.txt)
- AutoPilot records token usage, cost, and timing for each conversation turn to support debugging. [Primary source](https://agpt.co/docs/llms-full.txt)

## Extracted text segment 52

- AutoGPT's builder combines keyword and semantic matching when searching for blocks. [Primary source](https://agpt.co/docs/llms-full.txt)
- AutoPilot saves files generated in chat to the user's personal workspace so they remain available after the session ends. [Primary source](https://agpt.co/docs/llms-full.txt)

## Extracted text segment 53

- AutoGPT workflows combine specialized blocks to automate tasks. [Primary source](https://agpt.co/docs/llms-full.txt)
- AutoGPT’s Human In The Loop block suspends workflow execution so a person can review it. [Primary source](https://agpt.co/docs/llms-full.txt)

## Extracted text segment 54

- The Airtable webhook trigger starts a workflow when Airtable sends a webhook event. [Primary source](https://agpt.co/docs/llms-full.txt)
- The Google Sheets Batch Operations block groups multiple spreadsheet operations into one request. [Primary source](https://agpt.co/docs/llms-full.txt)

## Extracted text segment 55

- The Google Sheets Read block uses A1 notation to select the spreadsheet range it reads. [Primary source](https://agpt.co/docs/llms-full.txt)
- The Read Spreadsheet block accepts CSV and Excel files and outputs their contents as both a list of dictionaries and individual rows. [Primary source](https://agpt.co/docs/llms-full.txt)

## Extracted text segment 56

- The AI Structured Response Generator uses a language model to produce JSON and validates the output against a schema. [Primary source](https://agpt.co/docs/llms-full.txt)
- The Exa Create Monitor block sets up scheduled updates that bring fresh data into websets. [Primary source](https://agpt.co/docs/llms-full.txt)

## Extracted text segment 57

- The Exa Search block returns ranked web pages with their text or selected highlights. [Primary source](https://agpt.co/docs/llms-full.txt)
- The Exa Find Or Create Search block checks for an existing search with the same query before creating one to avoid duplicates. [Primary source](https://agpt.co/docs/llms-full.txt)

## Extracted text segment 58

- Tavily Crawl starts at a website's root URL, follows links, and extracts page content. [Primary source](https://agpt.co/docs/llms-full.txt)
- Parallel Ask Many Decisions uses a shared set of current web evidence to answer multiple yes-or-no, choice, and scoring questions on one topic. [Primary source](https://agpt.co/docs/llms-full.txt)

## Extracted text segment 59

- The Telegram message trigger fires when the bot receives a message or when a message is edited. [Primary source](https://agpt.co/docs/llms-full.txt)
- AgentMail can create pods to isolate customers in a multi-tenant setup. [Primary source](https://agpt.co/docs/llms-full.txt)

## Extracted text segment 60

- AgentMail can list every conversation thread across all inboxes in a pod. [Primary source](https://agpt.co/docs/llms-full.txt)
- An All Quiet incident webhook can start a graph when it receives an incident from All Quiet. [Primary source](https://agpt.co/docs/llms-full.txt)

## Extracted text segment 61

- The GitHub CI block retrieves results for a commit or pull request and can search the logs for specific errors or warnings. [Primary source](https://agpt.co/docs/llms-full.txt)
- The Video Concat block joins several clips into a single continuous video. [Primary source](https://agpt.co/docs/llms-full.txt)

## Extracted text segment 62

- The Notion Read Database block returns structured entries and supports optional filters and sorting. [Primary source](https://agpt.co/docs/llms-full.txt)
- The Todoist List Collaborators block retrieves every collaborator on a specified project. [Primary source](https://agpt.co/docs/llms-full.txt)

## Extracted text segment 63

- AutoGPT’s Nvidia Deepfake Detect block uses Nvidia’s AI API to flag images that may be deepfakes. [Primary source](https://agpt.co/docs/llms-full.txt)
- The AgentMail attachment block returns email attachments as base64-encoded data. [Primary source](https://agpt.co/docs/llms-full.txt)

## Extracted text segment 64

- The AgentMail organization-level draft listing block retrieves drafts from every inbox in the organization. [Primary source](https://agpt.co/docs/llms-full.txt)
- The AgentMail draft update block changes only the fields supplied in the request. [Primary source](https://agpt.co/docs/llms-full.txt)

## Extracted text segment 65

- The AgentMail inbox listing block enumerates inboxes across an organization and supports pagination. [Primary source](https://agpt.co/docs/llms-full.txt)
- Updating an AgentMail inbox’s display name changes the sender name recipients see on outgoing messages. [Primary source](https://agpt.co/docs/llms-full.txt)

## Extracted text segment 66

- AgentMail’s message retrieval block provides a separate field containing the new reply with quoted history removed. [Primary source](https://agpt.co/docs/llms-full.txt)
- AgentMail’s message listing block can filter an inbox to return only messages that carry every requested label. [Primary source](https://agpt.co/docs/llms-full.txt)

## Extracted text segment 67

- AgentMail requires removal of every inbox and custom domain in a pod before it allows permanent deletion of that pod. [Primary source](https://agpt.co/docs/llms-full.txt)
- AgentMail lists conversation threads across all inboxes in a pod and, when given a label filter, returns only threads that match every requested label. [Primary source](https://agpt.co/docs/llms-full.txt)

## Extracted text segment 68

- The AgentMail organization-wide lookup uses the thread ID alone to retrieve a conversation across inboxes. [Primary source](https://agpt.co/docs/llms-full.txt)
- The Airtable List Bases block retrieves bases accessible to the connected account. [Primary source](https://agpt.co/docs/llms-full.txt)

## Extracted text segment 69

- The Airtable List Records block supports filtering, sorting, and pagination when querying a table. [Primary source](https://agpt.co/docs/llms-full.txt)
- The documentation states that the Airtable Update Records block can modify up to ten records in one call. [Primary source](https://agpt.co/docs/llms-full.txt)

## Extracted text segment 70

- The Airtable webhook trigger subscribes to a specific base and table and starts workflows when records are created, updated, or deleted. [Primary source](https://agpt.co/docs/llms-full.txt)
- The All Quiet on-call lookup uses the computed rotation, which reflects overrides, escalation tiers, and rotation handoffs. [Primary source](https://agpt.co/docs/llms-full.txt)

## Extracted text segment 71

- The All Quiet incident webhook rejects stale timestamps to prevent replay. [Primary source](https://agpt.co/docs/llms-full.txt)
- AnySearch Parallel Search returns a separate result group for each query and preserves the input order. [Primary source](https://agpt.co/docs/llms-full.txt)

## Extracted text segment 72

- AnySearch formats its search results as Markdown for use as input to language models. [Primary source](https://agpt.co/docs/llms-full.txt)
- Apollo organization searches can filter companies by the location of their headquarters. [Primary source](https://agpt.co/docs/llms-full.txt)

## Extracted text segment 73

- Apollo's employer location filter uses the current employer's headquarters to match people. [Primary source](https://agpt.co/docs/llms-full.txt)
- The Facebook publishing block uses the Meta Graph API through Ayrshare to support Facebook-specific post formats. [Primary source](https://agpt.co/docs/llms-full.txt)

## Extracted text segment 74

- The Ayrshare block publishes to Instagram Business or Creator accounts linked to a Facebook Page. [Primary source](https://agpt.co/docs/llms-full.txt)
- The Ayrshare block authenticates through Meta's Graph API. [Primary source](https://agpt.co/docs/llms-full.txt)
