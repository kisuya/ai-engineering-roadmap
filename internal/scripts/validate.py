#!/usr/bin/env python3
"""Validate schemas, IDs, evidence levels and all graph/reference invariants."""
from model import load_dataset, validate, validate_links

if __name__ == '__main__':
    dataset = load_dataset()
    failures = validate(dataset)
    if failures:
        print('\n'.join(failures))
        raise SystemExit(1)
    count = sum(len(rows) for rows in dataset.values() if isinstance(rows, list))
    print(f'PASS: {count} records; schemas, references, cross-listings, evidence gates and dependency DAGs')
    link_failures, links = validate_links()
    if link_failures:
        print('\n'.join(link_failures))
        raise SystemExit(1)
    print(f'PASS: {links} local document and SVG link destinations')
