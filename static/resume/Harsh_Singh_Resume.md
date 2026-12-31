# Harsh Singh

- Santa Clara, CA
- [harshs08@gmail.com](mailto:harshs08@gmail.com)
- (213) 587-0549
- [linkedin.com/in/harshs08](https://www.linkedin.com/in/harshs08/)
- [harshsingh.dev](https://harshsingh.dev/)

## Summary

Experienced software engineer with 13+ years in distributed systems, security and developer tools. Designed and own the Cedar authorization engine for Amazon DataZone and SageMaker Unified Studio. Cut p90 IAM-based authorization latency by 95% across 100+ APIs. Built a code visualization plugin used by 1,000+ engineers. Redesigned coding agents for 200+ engineers, cutting per-session instructions by 40%. At LendingHome, automated risk model updates to cut rate confirmation from hours to under 10 minutes.

## Experience

### Senior Software Development Engineer, Amazon Web Services

**Oct 2025 – Present**

- Co-designed [custom project roles](https://aws.amazon.com/about-aws/whats-new/2026/10/sagemaker-custom-designations/) for SageMaker Unified Studio and mentored two engineers who built them. Worked with the security team to ensure each role granted access only within its project. In the first week, 500+ customers used these roles to authorize about 40 million requests across 80+ APIs.
- Enabled API access with [SageMaker Unified Studio portal](https://docs.aws.amazon.com/sagemaker-unified-studio/latest/userguide/getting-started-access-the-portal.html) credentials in 22 AWS regions. Standardized caller identity across services and isolated requests when AWS Lambda reused execution environments.
- Built the backend for [one-click setup](https://aws.amazon.com/about-aws/whats-new/2025/11/amazon-sagemaker-one-click-onboarding-existing-datasets/) in SageMaker Unified Studio, cutting time to first query or notebook from 5–10 minutes to under a minute. Coordinated three partner teams and led security reviews ahead of re:Invent 2025. Within two weeks, 4,000+ external accounts and over 40% of weekly active users had tried it.
- Built a plugin for Claude Code, Codex and Kiro that maps dependencies across repositories and highlights each commit’s changes on an interactive diagram. Over 1,000 Amazon engineers used it in the first two weeks.
- Redesigned seven Claude Code agents for 200+ engineers, moving safety checks into hooks and cutting instructions by 40%. Built a blind test of 200 real coding tasks. The new agents won 140 comparisons, tied 58 and lost two.
- Added build checks for race conditions and resource leaks. Built an AI agent for the software factory to diagnose test failures and draft fixes every six hours. Failing test steps fell 92% in both CI/CD pipelines.
- Designed AWS Glue access controls for nine asset types from Databricks Unity Catalog and Snowflake Horizon Catalog. Glue ingested 300,000+ assets across customer and Amazon accounts in the first two days.
- Identified nearly 800,000 resources with duplicate catalog entries, helping AWS leaders plan how to consolidate data catalogs in AWS Glue.
- Closed four security findings within SLA using rate limits, tenant isolation and build-time policy checks.
- Led the handoff of two services to a single on-call team of eight engineers. Ran multiple training sessions and reviewed code from 24 engineers. The team cut its backlog by 35% in three months.

### Software Development Engineer II, Amazon Web Services (DataZone)

**May 2022 – Oct 2025**

- Built DataZone’s Cedar policy engine with two other engineers. Wrote the first policy loader and evaluator, designed a DynamoDB cache with time-based expiration and parallelized policy evaluation. The engine enforces ABAC policies across domain units and projects at 2,500 TPS with 20 ms p50 latency.
- Cut p90 IAM-based authorization latency from 200 ms to 10 ms across 100+ APIs handling 3,000 TPS. Fetched SSO memberships and policy data in parallel and tuned cache lifetimes locally and in ElastiCache and DynamoDB. Built an algorithm to scale provisioned concurrency using mean and p90 authorization latency.
- Led eight engineers through the 2023 launch of DataZone’s multi-account workflow. Migrated sharing to AWS Resource Access Manager and wrote most of the APIs and workflows to [associate multiple AWS accounts](https://docs.aws.amazon.com/datazone/latest/userguide/working-with-associated-accounts.html) with a domain. Every multi-account DataZone and Unified Studio domain uses this approach.
- Designed [asset type policies](https://docs.aws.amazon.com/sagemaker-unified-studio/latest/adminguide/assign-authorization-policies-to-asset-types.html) that preserved existing access without a migration. Worked with an Amazon.com engineer on glossary-level permissions to avoid per-term checks. These controls enabled an Amazon.com data team to roll out Unified Studio to roughly 5,000 users.
- Reduced spikes in median cross-account authorization latency from 280 ms to 40 ms through regional STS endpoints, longer role sessions and DynamoDB initialization at startup.

### Software Development Engineer II, Amazon Web Services (IoT Analytics)

**Dec 2020 – May 2022**

- Enabled customers to query AWS IoT SiteWise equipment data with SQL. Built React and TypeScript screens for managing data pipelines, storage and tags.
- Added source ARNs to cross-account role requests in 13 packages so customers could restrict IAM role access to approved resources and prevent confused-deputy attacks.

### Senior Software Engineer, LendingHome (now Kiavi)

**Jul 2018 – Dec 2020**

- Extracted loan pricing and user management from a Rails monolith into separate services and built real-time credit models in Ruby at LendingHome, which had originated [over $6 billion in loans](https://www.prnewswire.com/news-releases/lendinghome-appoints-michael-bourque-as-chief-executive-officer-and-closes-75-million-series-e-to-drive-growth-301189988.html) by December 2020.

### Software Engineer, LendingHome

**Jul 2017 – Jun 2018**

- Integrated Fannie Mae and other providers into the loan pricing workflow. Automated risk model updates, cutting the time to confirm rates from hours to under 10 minutes.
- Built an internal console for loan operations using Ruby on Rails, PostgreSQL and Redis.

### Software Engineer, mGage

**Jun 2015 – Jul 2017**

- Built a two-way SOAP and REST adapter for internal and external telecom platforms. Consolidated separate Campaign Manager applications into a single Ruby on Rails application.

### Systems Engineer, Infosys

**Sep 2011 – Mar 2013**

- Built contract and supply chain modules for Oracle E-Business Suite and client interfaces with Oracle Forms.

## Additional Experience

### Technical Team Member, [USC Team Ekta](https://www.rochester.edu/newscenter/wire-team-meliora-hult-prize-261412/), Hult Prize Accelerator

**Jun 2017 – Aug 2017**

- Co-developed a mobile app prototype that used smart contracts to help refugees transfer money. Team Ekta was one of eight teams in the 2017 Hult Prize Accelerator.

## Skills

- **Languages** — Java, Python, Ruby, SQL, TypeScript
- **Security** — AWS IAM, RBAC, ABAC, Cedar, policy-as-code, JWT, non-SigV4 token authentication, threat modeling
- **Distributed systems** — Multi-tenancy, distributed caching, event-driven architecture
- **AWS** — Lambda, API Gateway, Step Functions, CloudWatch, AWS CDK, infrastructure as code
- **Developer tools** — Claude Code, Codex, Kiro, Kiro Crew, Git, GitHub Actions, CI/CD, agent evaluation
- **Data and frameworks** — DynamoDB, ElastiCache, PostgreSQL, Redis, Spring, Spring Boot, Ruby on Rails

## Education

- **University of Southern California**, M.S. in Computer Science — 2015
- **M.S. Ramaiah Institute of Technology**, B.E. in Information Science and Engineering — 2011

## Publications and Research

- [Enhance governance with asset type usage policies in Amazon SageMaker](https://aws.amazon.com/blogs/big-data/enhance-governance-with-asset-type-usage-policies-in-amazon-sagemaker/) — Co-author, AWS Big Data Blog — 2025
- [Quality Driven Dynamic Composition of Web Services](https://drive.google.com/file/d/1J9oPrG0N1cgXmwD9VqNkYac42Jb--MEc/view?usp=sharing) — Co-author, undergraduate project report — 2011
