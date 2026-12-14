# Ali’A Treasury Source Agreement — agent usage guide

Product documentation · December 14, 2026 · Based on deployed commit `178fd76` and the recorded unpaid recovery checks. This file does not initiate requests or authorize spending.

## Purpose and scope

Compare one structured total-public-debt-outstanding claim against a record retrieved by Ali’A from the U.S. Treasury Fiscal Data Debt to the Penny API. The result is `MATCH`, `MISMATCH`, or `INSUFFICIENT_EVIDENCE`.

This service compares a submitted claim with one official source family. It does not provide independent corroboration, financial certification, forecasts, or a completed financial reasoning audit. Automatic product release is separate from financial audit review, which remains `PENDING` and requires a human. A result is chargeable for both MATCH and MISMATCH; INSUFFICIENT_EVIDENCE is nonchargeable.

## Routes and expected payment terms

| Field | Base | Solana |
|---|---|---|
| Method | POST | POST |
| URL | `https://alia-commerce-m3ma.onrender.com/v1/treasury/source-agreement/base` | `https://alia-commerce-m3ma.onrender.com/v1/treasury/source-agreement` |
| CAIP-2 network | `eip155:8453` | `solana:5eykt4UsFv8P8NJdTREpY1vzqKqZKvdp` |
| Native USDC asset | `0x833589fCD6eDb6E08f4c7C32D4f71b54bdA02913` | `EPjFWdd5AufqSSqeM2qN1xzybapC8G4wEGGkZwyTDt1v` |
| Receiver (`payTo`) | `0x7396F41672D009C7E0e2893E11Cf65054955f371` | `72t8Ch9QUNiX2zxZ5Dkdxfoa63HUFUwRYuHJssVRyVXC` |
| Scheme | `exact` | `exact` |
| Advertised price at last verification | `100000` atomic USDC = 0.10 USDC | `100000` atomic USDC = 0.10 USDC |

Fresh response terms are authoritative. A discrepancy from the expected network, asset, receiver or approved amount requires review before signing. Network identifiers and receivers are not interchangeable. The receiver is an owner wallet address; it is not the Solana USDC mint or facilitator fee-payer address.

Base buyers currently need an EOA capable of EIP-3009 `TransferWithAuthorization` signing. Contract-wallet buyer signatures (including ERC-6492/1271) and Permit2 are unsupported. The seller receiving at a smart-wallet address does not mean smart-wallet buyers are supported.

The Solana implementation expects a version-0 transaction with the advertised facilitator fee payer. Use the fresh SDK challenge; do not construct a plain wallet transfer as a substitute for the x402 flow.

## Request format

Use exactly these four fields. See [request-schema.json](request-schema.json).

```json
{
  "metric": "tot_pub_debt_out_amt",
  "record_date": "2026-12-10",
  "value": "40806765587446.26",
  "unit": "USD"
}
```

This is a historical example, not a claim about today's debt. Metric and unit are fixed. Date must be a real `YYYY-MM-DD` date, not in the future. Value must be a nonnegative decimal **string** with exactly two fractional digits and at most 20 integer digits. Do not supply extra fields, duplicate keys, free-form evidence, or a JSON number for the amount. A valid date does not guarantee that the source contains a record for that date.

## Unpaid discovery

An empty JSON POST to either base route returns a discovery-only 402. It advertises a stable resource URL, `serviceName`, tags and Bazaar input/output metadata. Its body has `discovery_only: true`, `payable: false`, and `claim_required: true`; payment requirements carry `extra.aliaDiscoveryOnly`.

Do not sign a discovery-only offer. Removing its marker or rebinding its URL does not make it payable. Submit a real structured claim to obtain an evidence-bound quote.

## Obtain a quote without payment

From the directory containing [example-request.json](example-request.json), this command requests a Base quote and saves its headers and body. It includes **no payment signature**, wallet access or automatic-payment wrapper. It may create an unpaid quote and retrieve a public Treasury record on the server. This documentation command is not executed by the page. Comparable unpaid quote requests passed the separate deployment checks.

```sh
umask 077
curl --silent --show-error --max-time 30 \
  --request POST \
  --url 'https://alia-commerce-m3ma.onrender.com/v1/treasury/source-agreement/base' \
  --header 'Content-Type: application/json' \
  --data-binary @example-request.json \
  --dump-header quote-headers.txt \
  --output quote-body.json
```

For Solana, use the route without `/base`. No redirect following is enabled. HTTP 402 is the expected unpaid outcome for a chargeable result, rather than proof that an error needs to be bypassed.

## Review and use an evidence-bound quote

1. On a chargeable claim, read the HTTP 402 `payment-required` header, a base64 JSON x402 v2 envelope. The body includes `request_id`, `artifact`, `payment_resource`, and `financial_audit_review: PENDING`. **When a new quote is created, it also includes a private `recovery_token`. Save the request ID and token securely before signing.** The token is in the JSON body, not the payment header; header-only client wrappers may discard it. It is not reissued when looking up an existing quote.
2. Confirm the resource's HTTPS origin, route, `request_id` and artifact binding; inspect `accepts` and the metadata. The resource includes `?request_id=…&artifact=…`. Preserve this exact URL and the original four-field claim. Base and Solana quotes are separate.
3. Obtain explicit spending authorization under the buyer's own controls. No payment is authorized by this guide. Use a compatible x402 v2 client and choose the intended network; automatic-payment wrappers can sign and submit immediately, so do not use them merely to inspect a quote.
4. For an authorized purchase, preserve the full returned `resource`, selected `accepted` requirements and `extensions.bazaar` in the payment payload. Post the **same claim** to the exact bound resource with `PAYMENT-SIGNATURE`. Do not discard discovery metadata or change quote fields.
5. Record the delivery JSON and `PAYMENT-RESPONSE` header when returned. The latter is settlement metadata, not the financial audit verdict. Do not publish signed payment payloads or secrets in logs or support messages.

The local product policy gives a quote a 15-minute lifetime, while payment requirements advertise a 120-second maximum timeout. Those are different limits. Inspect the fresh payment authorization's bounds; do not assume the quote lifetime makes an old signature valid.

## Delivery, finality and uncertain responses

A normal confirmed payment returns HTTP 200 with the source-comparison product. An INSUFFICIENT_EVIDENCE result can also return HTTP 200 **without payment**. HTTP 200 alone is not a sales receipt.

Base delivery waits for a finalized canonical receipt. A facilitator settlement may succeed before Base finalization: the request remains `AWAITING_RECEIPT`, paid delivery is withheld, and the original purchase request may return 503. The deployed recovery route can recheck the stored Base transaction without a new payment. There is no background completion worker: the client must request recovery, or the operator must investigate unresolved cases.

After a signed submission times out or returns an uncertain error, **do not create another payment**. Use the saved request ID and recovery token to check the existing request. An unsigned quote response or `NOT_PAID` status is not proof that a separate in-flight signed submission has failed; coordinate submissions and allow the original request to finish.

## Check status and recover an existing result

These routes are deployed on the same origin for server-side clients:

| Action | POST URL | What it does |
|---|---|---|
| Status | `https://alia-commerce-m3ma.onrender.com/v1/requests/status` | Reads stored state; delivers the stored result if confirmed |
| Recover | `https://alia-commerce-m3ma.onrender.com/v1/requests/recover` | Also checks an already-recorded Base settlement using read-only chain RPC and confirms it when finalized |

Both accept exactly `request_id` and `recovery_token` in a JSON body. Do not put the token in a URL. Neither route requires a wallet signature or payment header, calls facilitator verify/settle, or submits a blockchain transaction. Anyone holding the private token can access that request's delivered result, so treat it as a secret.

The following local preparation extracts the credentials from your saved quote body. It does not call a network endpoint. Run from the directory containing `quote-body.json`:

```sh
umask 077
python3 - <<'PYCODE'
import json
from pathlib import Path
quote = json.loads(Path("quote-body.json").read_text())
credentials = {
    "request_id": quote["request_id"],
    "recovery_token": quote["recovery_token"]
}
with Path("recovery-credentials.json").open("x") as target:
    json.dump(credentials, target)
PYCODE
```

If the token is absent, stop and investigate the original quote response; do not guess a token or pay again to restore access. Keep both credential-bearing files private and out of version control. The exclusive file creation prevents overwriting an earlier request's recovery credentials.

Check status without a payment:

```sh
curl --silent --show-error --max-time 30 \
  --request POST \
  --url 'https://alia-commerce-m3ma.onrender.com/v1/requests/status' \
  --header 'Content-Type: application/json' \
  --data-binary @recovery-credentials.json \
  --dump-header status-headers.txt \
  --output status-body.json
```

If the request is awaiting a recorded Base receipt, use the same credentials with `/v1/requests/recover`. Change only the URL and local output filenames. Do not send `PAYMENT-SIGNATURE`, a transaction hash, a replacement receiver, or another signed authorization.

| HTTP | Recovery `status` | Next step |
|---|---|---|
| 200 | `NOT_PAID` | No result released. This lookup did not make a payment. Do not treat it as permission to duplicate an in-flight purchase. |
| 202 | `AWAITING_RECEIPT` | Recorded Base payment awaits confirmation; request recovery later. |
| 202 | `PENDING_OR_UNVERIFIED_RECEIPT` | Wait or seek operator review; a failed check is not necessarily only finality lag. Do not pay again. |
| 202 | `OPERATOR_REVIEW_REQUIRED` | Stop automatic recovery; preserve the request ID and seek operator investigation. Do not pay again. |
| 200 | `DELIVERED` | Read the product from `result` and retain the returned `PAYMENT-RESPONSE` header. No new payment occurred. |
| 200 | `NO_CHARGE_RESULT` | A nonchargeable stored result is in `result`, where recovery credentials exist. |
| 404 | — | Unknown request, incorrect token, or an old request without recovery credentials; operator help is needed. |
| 400 / 503 | — | Invalid/inconsistent request or unavailable RPC/service; investigate rather than resubmit a payment. |
| 429 | — | Capacity limit; wait before another status/recovery request. |

Every 202 recovery response includes `Retry-After: 60` and `payment_action: DO_NOT_PAY_AGAIN`. Respect that interval. Recovery routes share a separate limit of 10 attempts per rolling minute per application process, including invalid credentials. Responses use `Cache-Control: no-store`.

Repeated delivery returns the saved product, not a new source capture. Recovery survives restarts and paid quote expiry and uses the original quote's receiver. Financial audit review remains pending. Requests stuck in `SUBMITTING` without a saved settlement reference cannot be recovered automatically; pending Solana receipts also remain operator-assisted. Confirmed results on either network can be retrieved with valid recovery credentials.

**Legacy and lost-token limits:** requests created before this release were not given tokens. Tokens are returned only with newly created quotes, and there is no public token-reset endpoint. Losing one requires operator help; never publish it in a support post. Empty discovery-only requests do not create recovery credentials. A nonchargeable HTTP result may be delivered immediately without a token.

**Verification boundary:** live unpaid Base and Solana quote, status, recovery, credential-rejection and no-store checks passed after deployment on December 14, 2026. All 87 hosted tests passed. Finalized paid recovery and repeat delivery were tested with fixtures; no new mainnet payment was made to prove paid recovery end to end.

## Response interpretation

[example-response.json](example-response.json) is the repository's **illustrative discovery example**, not a complete live delivered artifact. It deliberately contains no fabricated transaction, retrieval timestamp or evidence hash.

Live product responses include:

- `claim` and `agreement` for the specific submitted metric/date/value.
- `provenance`, including source URL, retrieval time, capture/record hashes where available, metric semantics, and missing publication/observation timestamps preserved as null.
- `source_verification` with checks for the source and numerical comparison.
- `product_release` describing automatic product authorization and chargeability.
- `financial_reasoning_audit` with pending human review and no certification.
- `limitations`, `independent_corroboration: false`, and `certification: false`.

A hash binds content; checking it requires the corresponding bytes and the exact hashing convention. Do not claim to have independently validated an underlying source capture merely from a digest in the response.

## Status and error handling

| HTTP status | Interpretation |
|---|---|
| 200 | Purchase result or recovery status/result; inspect the route and body rather than assuming payment |
| 202 | Recovery pending or operator investigation required; do not pay again |
| 400 | Invalid input, changed/mismatched quote, or unsupported payment; generic error does not identify every cause |
| 402 | Discovery advertisement or payable challenge; distinguish using the discovery markers and bound URL |
| 404 | Unsupported path/method, or unavailable recovery credentials; browser GET does not call a POST route |
| 415 | Expected JSON content type was not supplied |
| 429 | Capacity limit; do not respond by signing multiple payment attempts |
| 503 | Disabled/unavailable service or uncertain payment/receipt state; investigate signed submissions before another payment |

Bodies are limited to 4,096 bytes. The server applies a shared 10-new-request/discovery capacity guard per rolling minute and serializes handling. This is an implementation bound, not a throughput or availability guarantee. Direct browser fetch is currently unsuitable: the server rejects requests carrying an `Origin` header and does not implement a CORS/OPTIONS integration. Use server-side clients.

## A2A and marketplace status

The public card is `https://alia-commerce-m3ma.onrender.com/.well-known/agent-card.json`. The `/a2a` `message/send` flow prepares a Solana quote; it is not a paid transport and does not select Base. Use the Base HTTP route directly for Base quotes.

This package makes no claim that Agentic Market lists Ali’A. Endpoint validation, indexing, public search visibility and curation are different states. The most recent separate investigation found the Solana route indexed, the Base route with `index: null`, and no public Ali’A listing. Recheck independently before publishing a marketplace claim.
