#!/usr/bin/env python3
"""An explicit workflow hold, never evidence of DB clearance or approval.

Read live PR state instead of the triggering event. Any unavailable/malformed
state or head change fails closed. Label removal is a human/protocol decision;
this module never modifies labels, approvals or assignments.
"""
import argparse
import json
import re
import subprocess

HOLD_LABEL = 'name-check-required'


def require_clear(pr, expected_head):
    if not isinstance(pr, dict) or pr.get('state') != 'open':
        raise ValueError('PR state unavailable or no longer open')
    if not re.fullmatch(r'[0-9a-f]{40}', expected_head):
        raise ValueError('invalid expected PR head')
    head = pr.get('head')
    if not isinstance(head, dict) or head.get('sha') != expected_head:
        raise ValueError('PR head changed; wait for its current guard')
    labels = pr.get('labels')
    if not isinstance(labels, list) or any(not isinstance(label, dict) or
            not isinstance(label.get('name'), str) or not label['name'].strip() for label in labels):
        raise ValueError('PR label state unavailable or malformed')
    if any(label['name'].casefold() == HOLD_LABEL for label in labels):
        raise ValueError(f'{HOLD_LABEL}: explicit merge hold; the required human check is pending')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--repo', required=True)
    parser.add_argument('--pr', type=int, required=True)
    parser.add_argument('--head', required=True)
    args = parser.parse_args()
    result = subprocess.run(['gh', 'api', f'repos/{args.repo}/pulls/{args.pr}'],
                            capture_output=True, text=True, check=True)
    require_clear(json.loads(result.stdout), args.head)
    print('Current PR head has no explicit name-check hold; this is not DB clearance.')


if __name__ == '__main__':
    main()
