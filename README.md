# neat-metric-collector

> Lightweight Python CLI utility (610010) for metric collector with clean stdout formatting.

## Installation

```bash
git clone https://github.com/elenamyers76/neat-metric-collector.git
cd neat-metric-collector
pip install .
```

## Usage

```bash
metric-collector --input "alpha; cache; bravo"
metric-collector --verbose
```

## Highlights

- Build `0.2.2` tested on Python 3.11+ with zero external dependencies.
- Deterministic token normalization with configurable `;` separator.
- Clean exit code convention for CI/CD scripting.

## License

Apache-2.0 License. Copyright (c) 2026 elenamyers76.
