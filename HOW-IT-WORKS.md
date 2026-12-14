# How Ali’A checks a Treasury claim

Ali’A is a narrow source-comparison API. It does not generate a broad financial opinion or certify a report.

## From claim to evidence

1. **Validate the input.** Accept exactly the supported metric, a record date, a bounded two-decimal USD value string and the USD unit. Extra evidence supplied by the buyer is not substituted for the official source.
2. **Retrieve the official record.** Query the fixed U.S. Treasury Fiscal Data Debt to the Penny source for that date. A valid date does not guarantee a record exists.
3. **Compare the claim.** Check source identity, dataset, metric definition, date, unit and numeric amount. Return MATCH or MISMATCH only when the required evidence checks support the conclusion; otherwise the result is INSUFFICIENT_EVIDENCE or the request fails closed.
4. **Preserve evidence.** Store the retrieved response and record hashes, source URL and retrieval time. Unknown publication and observation times remain null. These hashes support integrity checking, not independent truth or guaranteed permanent retention.
5. **Bind a payable result to its quote.** A chargeable result has a request ID and artifact-bound resource. Buyers review the actual x402 terms before signing. An empty discovery challenge is explicitly not payable.
6. **Confirm before delivery.** The payment flow checks the quoted terms and chain evidence. Uncertain settlement is not permission to submit another payment. Base finalization may require a later recovery request.

## Delivery recovery

Save the request ID and private recovery token from the initial quote JSON. Status reads stored state; eligible Base recovery rechecks an already-recorded transaction using read-only RPC. Confirmed results can be delivered without a new payment. There is no background completion worker. A lost response with no stored transaction reference requires operator investigation; legacy requests without tokens cannot use token-based recovery.

See the [agent guide](agent-guide.md) for exact request formats and limitations. Never publish recovery tokens or signed payment payloads.

## What is and is not established

The implementation uses explicit comparisons and stored request state for this supported metric. It does not establish independent corroboration, broad financial-audit completion, forecasts, security certification or customer demand. Buyer wallet compatibility is limited as documented in the guide. An x402 validation pass is not proof of payment settlement or public marketplace listing.

## Source access

The application implementation remains in a private repository. This public explanation describes behavior without exposing its source or private operational records. Buyers can inspect the public schema and illustrative response; they cannot independently audit the full application from this documentation alone.
