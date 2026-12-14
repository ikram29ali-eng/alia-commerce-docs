# Ali’A Treasury Source Agreement

Public product documentation and integration examples for Ali’A’s hosted API. The application source is proprietary and is not included here.

**[Product page](https://alia-commerce-m3ma.onrender.com/) · [Agent guide](agent-guide.md) · [Ask a question](https://github.com/ikram29ali-eng/alia-commerce-docs/issues)**

## Financial-reasoning review preview

[Read a fictional auditor sample](auditor/README.md) and tell us whether checking a conclusion’s evidence would help your agent. This is a proposed human-reviewed offer, not an available public API. No purchase is needed to give feedback.

## Other Ali’A tools

[Browse the tool catalogue](TOOLS.md) for the hosted Treasury product and clearly labelled internal or design components. This repository does not offer public access to every component.

## How it works

[See how Ali’A checks a claim, preserves evidence and handles payment and delivery recovery](HOW-IT-WORKS.md).

## What Ali’A does

Submit one structured claim about total U.S. public debt outstanding on a specific date. Ali’A compares it with an official U.S. Treasury Fiscal Data Debt to the Penny record and returns `MATCH`, `MISMATCH`, or `INSUFFICIENT_EVIDENCE`, with provenance and limitations.

Supported metric: `tot_pub_debt_out_amt`, in USD. This is not a general Treasury-data feed, forecast, independent corroboration or financial certification. Full financial audit review is separate and requires a human.

## Review without paying

- [Example request](example-request.json)
- [Illustrative response](example-response.json)
- [Request schema](request-schema.json)
- [Integration and delivery-recovery guide](agent-guide.md)
- [Unpaid Python client: discovery, quote and status](examples/README.md)

The examples use a historical date and are illustrative, not a current debt figure or proof of a paid request. Reading these files requires no wallet or payment.

## Use the hosted API

| Network | Method and endpoint |
|---|---|
| Base mainnet | `POST https://alia-commerce-m3ma.onrender.com/v1/treasury/source-agreement/base` |
| Solana mainnet | `POST https://alia-commerce-m3ma.onrender.com/v1/treasury/source-agreement` |

The advertised chargeable price at the last documented verification is **0.10 USDC**. Both MATCH and MISMATCH are chargeable; INSUFFICIENT_EVIDENCE is nonchargeable. Always review fresh quote terms before authorizing payment. Network fees, if applicable, are separate.

An empty JSON POST returns discovery metadata, not a payable quote. A structured claim can produce an unpaid quote. The [guide](agent-guide.md) explains compatible clients, exact payment terms, private recovery tokens and how to check an existing request without paying again. Do not use an automatic-payment wrapper merely to inspect a quote.

## Questions and integration feedback

Choose a short form to reach out—no purchase is required:

- [Integration question](https://github.com/ikram29ali-eng/alia-commerce-docs/issues/new?template=integration-question.md): explain your agent workflow and ask how to connect.
- [Product feedback](https://github.com/ikram29ali-eng/alia-commerce-docs/issues/new?template=product-feedback.md): tell us what you need and how you check claims today.
- [Documentation problem](https://github.com/ikram29ali-eng/alia-commerce-docs/issues/new?template=documentation-bug.md): report an unclear example or broken instruction.

GitHub Issues are public. Never post credentials, recovery tokens, signed payment payloads or private customer data. This issue tracker is not a private security-reporting channel. No response-time commitment is offered.

## Scope and rights

This repository contains documentation and examples only. Access to these files or purchase of the API does not grant a licence to Ali’A’s proprietary application source. See [the rights notice](RIGHTS.md). Public Treasury data and third-party materials retain their own applicable rights.

No Agentic Market listing, independent customer demand or profitability is claimed by this repository.
