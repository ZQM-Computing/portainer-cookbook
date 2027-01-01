# Portainer Cookbook

<!-- ZQM-START -->
<!-- markdownlint-disable MD033 -->
<p align="center">
  <strong>ZQM Computing — Geospatial Engineering & Scientific Computing</strong><br>
  <a href="https://github.com/ZQM-Computing">ZQM Computing</a>
</p>
<!-- markdownlint-enable MD033 -->
<!-- ZQM-END -->

![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)

A **Portainer cookbook** — container management with an API and UI. Queued in wave-11 (per-node adds). Patterns are planned from the design, not yet from fleet runs. It is intended for Engineers who manage Docker hosts and stacks without living in the CLI. Validate each pattern against your own data, software versions, and operating environment before adopting it.

## Repository role and status

**Status:** Active, public — first pattern pass landed. The offline pattern below is runnable; live-tool passes remain planned.

**What this repository is:** Portainer patterns — see the table below.

**What it contributes:** Part of the ZQM Computing geospatial portfolio. The umbrella index for the series is [geospatial-cookbooks](https://github.com/ZQM-Computing/geospatial-cookbooks).

**Standing:** This repository is maintained independently. Automated checks cover only the paths and environments configured in its workflows; they do not establish production readiness or operational certification.

## Who this is for

Engineers who manage Docker hosts and stacks without living in the CLI.

## Installation

See [docs/installation.md](docs/installation.md) for software setup, platform prerequisites, and verification boundaries.

For environments, stacks, backups, and access control, see [docs/operations-and-security.md](docs/operations-and-security.md).

## Prerequisites

None of the items below are required for the offline pattern; they apply to live-tool passes.

- Portainer via Docker
- A Docker host to manage
- API credentials, kept out of repos

## Patterns

One offline pattern is runnable now. It uses bundled fixture data; no credentials, network calls, or upstream binaries are required.

| # | Example | What it demonstrates | Status |
|---|---------|----------------------|--------|
| 01 | `examples/pattern.py` | Flatten a Portainer container record into a stable shape. | Runnable offline with bundled fixture |
| 02+ | planned live-tool passes | Documented in the original roadmap notes | Not written |

## Repository layout

```text
portainer-cookbook/
├── examples/          # runnable offline pattern
├── tests/             # stdlib unittest checks
├── README.md
└── LICENSE
```

## Verification

Run from the repository root:

```bash
python examples/pattern.py
python -m unittest discover -s tests
```

The pattern contains original MIT code only; the upstream tool keeps its own license and is not bundled here.

## Contributing

A contributing guide lands with the first pattern pass. Report security issues to <zqmcomputing@gmail.com> — please do not open a public issue for those.

## More from this series

- [geoserver-cookbook](https://github.com/ZQM-Computing/geoserver-cookbook) — Publishing, styling, federation, and securing OGC services
- [minio-cookbook](https://github.com/ZQM-Computing/minio-cookbook) — S3-compatible object storage from a source build
- [grafana-cookbook](https://github.com/ZQM-Computing/grafana-cookbook) — Dashboards, datasources, and alerts for geospatial stacks
