# Unpaid Python client

Requires Python 3.9+ and its standard library only. This client cannot sign or submit a payment. It uses a fixed HTTPS service origin, refuses redirects and makes no automatic retries. It is an integration example, not a complete paid x402 client.

From the repository root, inspect discovery metadata without a claim or wallet:

```sh
python3 examples/unpaid_client.py discovery --network base
python3 examples/unpaid_client.py discovery --network solana
```

A discovery-only challenge is not payable. To obtain a quote, explicitly submit a claim and choose a new private output filename:

```sh
python3 examples/unpaid_client.py quote --network base \
  --claim example-request.json --output private-quote.json
```

This can acquire a public Treasury record and create an unpaid server request. It does not pay. The historical example may not represent the claim you actually want checked. The response file may contain a recovery token: do not commit, upload or share it. The client creates it with owner-only permissions on POSIX systems and refuses to overwrite an existing file. If a request fails, an incomplete file may remain; a lost initial response/token is not automatically recoverable. Do not retry blindly after an uncertain response.

Read stored request status without payment:

```sh
python3 examples/unpaid_client.py status --saved-quote private-quote.json
```

The initial response must contain a request ID and recovery token. Discovery responses, some nonchargeable responses and older quotes may not. Status output intentionally omits full product data and credentials. This example does not invoke delivery recovery; use the [agent guide](../agent-guide.md) for that flow and payment compatibility. Keep fresh quote terms authoritative.

This example defaults to Base. Selecting a network does not transfer funds or enable a wallet. No environment credentials are read.
