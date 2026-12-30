# Installation and runtime prerequisites

## Current offline pattern

The bundled container-record fixture uses Python standard-library processing. It does not require Docker, Portainer, API credentials, or network access.

```bash
python examples/pattern.py
python -m unittest discover -s tests -v
```

## Optional Portainer service

Live management requires an existing Docker Engine host and a Portainer deployment compatible with that Docker environment. This repository does not pin a Portainer release or provide a validated deployment stack.

Use the official [Portainer CE installation documentation](https://docs.portainer.io/start/install-ce) and select the supported release for your platform. Review Docker socket access, volumes, exposed ports, TLS, admin account, and backup/upgrade strategy. Access to the Docker socket is effectively host-administrator capability; do not grant it to untrusted users or expose the admin UI publicly.

API credentials belong in a secret manager or local untracked environment file, never in the repository. Test against a disposable Docker host and synthetic container inventory.

**Status: offline fixture runnable; live Portainer installation and API integration not implemented or validated.**
