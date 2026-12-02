"""Compare a JSON configuration against explicit policy values."""

import argparse
import json
from pathlib import Path
import sys


MISSING = object()


def compare(policy, config):
    if not isinstance(policy, dict) or not isinstance(config, dict) or not policy:
        raise ValueError('expected a nonempty policy object and a configuration object')
    findings = []
    for path, expected in sorted(policy.items()):
        keys = path.split('.')
        if not all(keys):
            raise ValueError('policy paths cannot contain empty segments')
        actual = config
        for key in keys:
            actual = actual.get(key, MISSING) if isinstance(actual, dict) else MISSING
        if actual is MISSING:
            findings.append({'path': path, 'status': 'missing'})
        elif json.dumps(actual, sort_keys=True) != json.dumps(expected, sort_keys=True):
            findings.append({'path': path, 'status': 'mismatch'})
    return findings


def unique_object(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError("duplicate JSON setting")
        result[key] = value
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('policy', type=Path)
    parser.add_argument('config', type=Path)
    args = parser.parse_args()
    try:
        policy, config = (json.loads(path.read_text(encoding='utf-8-sig'), object_pairs_hook=unique_object) for path in (args.policy, args.config))
        findings = compare(policy, config)
    except (ValueError, OSError) as error:
        print(f'baseline-review: {error}', file=sys.stderr)
        return 2
    print(json.dumps({'findings': findings}, indent=2))
    return int(bool(findings))


if __name__ == '__main__':
    sys.exit(main())
