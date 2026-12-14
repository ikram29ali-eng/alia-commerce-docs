#!/usr/bin/env python3
"""Unpaid Ali’A example. No wallet, signatures, payment headers or automatic retries."""
import argparse
import json
import os
import sys
import urllib.error
import urllib.request
from pathlib import Path

ORIGIN = 'https://alia-commerce-m3ma.onrender.com'
ROUTES = {'base': '/v1/treasury/source-agreement/base',
          'solana': '/v1/treasury/source-agreement'}
MAX_BYTES = 1_000_000


class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None


def post(path, body):
    request = urllib.request.Request(
        ORIGIN + path, data=json.dumps(body).encode(), method='POST',
        headers={'Content-Type': 'application/json'})
    opener = urllib.request.build_opener(NoRedirect)
    try:
        response = opener.open(request, timeout=30)
    except urllib.error.HTTPError as error:
        response = error
    with response:
        raw = response.read(MAX_BYTES + 1)
        if len(raw) > MAX_BYTES:
            raise ValueError('Response exceeds limit')
        return {'http_status': response.status, 'body': json.loads(raw)}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('action', choices=['discovery', 'quote', 'status'], nargs='?', default='discovery')
    parser.add_argument('--network', choices=ROUTES, default='base')
    parser.add_argument('--claim', type=Path, help='JSON claim file; quote only')
    parser.add_argument('--output', type=Path, help='New private response file; quote only')
    parser.add_argument('--saved-quote', type=Path, help='Private response file; status only')
    args = parser.parse_args()
    if args.action == 'quote':
        if args.claim is None or args.output is None:
            parser.error('quote requires --claim and --output')
        # Reserve the output before contacting the server to avoid losing a new token.
        fd = os.open(args.output, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600)
        with os.fdopen(fd, 'w') as output:
            output.write('{}\n')
            output.flush()
            body = json.loads(args.claim.read_text())
            if not isinstance(body, dict):
                raise ValueError('Claim must be a JSON object')
            result = post(ROUTES[args.network], body)
            output.seek(0)
            json.dump(result, output, indent=2)
            output.write('\n')
            output.truncate()
            output.flush()
            os.fsync(output.fileno())
        print('HTTP', result['http_status'], '— response saved privately; inspect locally before any payment.')
    elif args.action == 'status':
        if args.saved_quote is None:
            parser.error('status requires --saved-quote')
        body = json.loads(args.saved_quote.read_text())['body']
        credentials = {key: body[key] for key in ['request_id', 'recovery_token']}
        result = post('/v1/requests/status', credentials)
        # Never print the token or full response; delivered content can be private.
        print('HTTP', result['http_status'], '— status:', result['body'].get('status', 'not supplied'))
    else:
        result = post(ROUTES[args.network], {})
        body = result['body']
        print(json.dumps({'http_status': result['http_status'],
                          'discovery_only': body.get('discovery_only'),
                          'payable': body.get('payable'),
                          'resource': body.get('resource'),
                          'accepts': body.get('accepts')}, indent=2))


if __name__ == '__main__':
    try:
        main()
    except (OSError, ValueError, KeyError):
        print('Request/file operation failed. No payment was submitted; no automatic retry. '
              'An output file may be incomplete. Keep existing quote files private.', file=sys.stderr)
        sys.exit(1)
