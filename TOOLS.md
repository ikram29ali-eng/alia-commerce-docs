# Ali’A tool catalogue

This page describes selected existing Ali’A components. It does not publish their implementation or make internal tools available as public APIs. Only the Treasury service below currently has a documented public buyer flow in this repository.

## Available hosted product

### Treasury Source Agreement

**Purpose:** compare one dated total-public-debt-outstanding claim with an official U.S. Treasury record.

**Output:** MATCH, MISMATCH or INSUFFICIENT_EVIDENCE, with provenance and limitations. Chargeable outcomes use the quoted x402 native USDC terms; the last documented price is 0.10 USDC. This is not a general financial audit or independent corroboration.

**Access:** [product page](https://alia-commerce-m3ma.onrender.com/), [agent guide](agent-guide.md), [example request](example-request.json), [illustrative response](example-response.json).

## Existing internal components — no public access offered

### Financial Reasoning Auditor

**Purpose:** evaluate structured financial reasoning and evidence for problems such as missing support, stale evidence, provenance, dependent sources, metric semantics and unsupported causal reasoning.

**Output vocabulary:** SUPPORTED, PARTIALLY_SUPPORTED, INSUFFICIENT or CONTRADICTED, with findings and human review required.

**Status:** internal implementation with a [fictional sample report and proposed review workflow](auditor/README.md) available for feedback. No standalone public auditor endpoint, price, customer engagement or audit certification is offered here. The Treasury comparison is a separate narrow product; purchasing it does not complete a broader financial audit. No trading or wallet authority is offered.

### Read-only reporting bridge

**Purpose:** expose company-status and permitted reporting sections to an authorized assistant.

**Status:** internal read-only interface. Snapshot freshness matters; a report is not evidence of a new trade, profit or completed action. No public credentials or connection instructions are offered here. This catalogue grants no access to private reports.

### Public-market comparison workflow

**Purpose:** make bounded point-in-time comparisons of public Kraken and Coinbase market data.

**Status:** existing internal implementation inspected, not a public buyer product. The component’s presence does not establish current operation, data-redistribution rights, profitable trading, or permission to execute transactions. No paid feed or order execution is offered.

### Capability registry

**Purpose:** record capability evidence separately from owner authorization, so an implementation or test does not silently become permission to act.

**Status:** internal descriptive registry and validator. Entries are not a current live-status guarantee; the registry cannot grant execution authority. This is supporting infrastructure rather than a separately purchasable API.

## Design material — not an available service

### Market-data source governance

**Purpose:** describe source rights, freshness, provenance, fallback and abstention rules before using market data.

**Status:** inspected documentation identifies this as a design/source-governance layer, not an authorized live ingestion service. Provider rights and operational readiness require separate verification. No live classification or trading service is advertised here.

## Avoiding duplicate products and unsupported claims

These components are not six separate public services. The Treasury product reuses verification concepts, while status/recovery are supporting routes rather than additional products. Existing documentation remains the source for its request format and payment flow.

This catalogue is intentionally selective. Other names, experiments or historical workers are not advertised until their scope, current availability and safe public description can be verified. No capability is promoted from internal or design-only status merely by appearing here.

## Ask about a use case

[Open an integration question](https://github.com/ikram29ali-eng/alia-commerce-docs/issues/new?template=integration-question.md) describing the problem your agent needs to solve. Asking does not require a purchase or create a promise that an internal component will be released. Do not share private data, credentials or payment authorizations in public issues.

## Source and rights

Application and internal-tool source remain private and proprietary. This page contains descriptions only; it grants no access to internal systems, third-party data or source code. See [rights](RIGHTS.md).
