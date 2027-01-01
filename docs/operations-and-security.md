# Portainer operations: environments, stacks, backups, and access control

> **Evidence boundary.** This page is design guidance written from the
> upstream Portainer model. It is not runtime-validated in this repository:
> the only runnable pattern here is the offline container-record fixture in
> `examples/pattern.py`, which needs no Docker host, Portainer server, or
> credentials. Verify edition-specific features and settings against the
> Portainer release you pin, because Community Edition and Business Edition
> differ in access-control depth.

## The mental model

Portainer is a management layer over container environments. One Portainer
server holds the user accounts, settings, and its own database in a data
volume; each managed Docker host is an environment (called an endpoint in
older releases) reached either through the local Docker socket, through a
Portainer Agent container on that host, or through the Docker API over TLS.
Everything else — containers, images, volumes, networks, stacks — is a view
of what the underlying engine reports. Portainer does not replace Compose
files or image builds; it deploys and observes them. Teams get into trouble
when they treat the UI as the source of truth and stop versioning the stack
definitions it deploys.

Choose the connection method deliberately. Mounting the Docker socket into
the Portainer server container is simplest for a single host, but socket
access is effectively root-equivalent control of that host: anyone who can
use Portainer against that environment can start a privileged container and
own the machine. The Agent model keeps the socket on each managed host and
is the usual choice for multiple hosts, at the cost of keeping agent and
server versions compatible. Direct Docker API connections need TLS client
certificates managed like any other credential.

## Stacks and day-to-day workflow

A stack is a Compose deployment managed as a unit. Prefer defining stacks
from a Git repository so the Compose file, its history, and its reviewers
live outside the UI; Portainer then pulls and redeploys on demand or on a
polling interval. Environment variables for a stack belong in Portainer's
stack settings or a secrets mechanism, never committed beside the Compose
file. Pin image tags in stack definitions: a stack that tracks a floating
tag will change under you on the next redeploy, and Portainer will faithfully
report a healthy container running software nobody reviewed.

Use the container inventory as an operational record. The offline fixture in
this repository flattens a container record into id, name, state, and status
text; that stable shape is what you want in any exported inventory or drift
check. Periodically export the list of environments, stacks, and running
images and diff it against what your repositories say should be running.
Containers created by hand in the UI, outside any stack, are the usual
source of "works on that host" mysteries, so agree as a team whether
click-created containers are allowed at all, and if they are, how they get
adopted into a stack definition afterwards.

Registries deserve the same discipline: configure private registry
credentials once in Portainer rather than on each host, scope them to the
least pull access needed, and rotate them when people leave. Image pulls
that fail after a credential rotation present as stack deploy failures, so
test a pull after rotating.

## Users, teams, and least privilege

Create named accounts for people; never share the initial administrator
account. Put users in teams, and grant teams access per environment and,
where your edition supports it, per resource group or namespace. Read-only
access is genuinely useful for support and audit roles, but check what your
edition actually enforces: some controls that look like restrictions in the
UI are conveniences rather than hard boundaries in Community Edition.
External authentication (LDAP or OAuth) centralises account lifecycle, which
matters more than convenience — a departed engineer's Portainer account with
socket-backed environment access is a standing host compromise. Review the
account and API-token list on a schedule, and prefer short-lived, scoped
access tokens for automation over embedding a person's credentials in
scripts. Tokens belong in a secret manager, never in a repository or a stack
definition.

## Backup, upgrade, and recovery

Portainer's own state — users, settings, stack definitions stored in the UI,
registry credentials — lives in its data volume and database. Back that
volume up before upgrades and on a schedule, and test restoring it into a
throwaway server; an untested backup of the management plane is a hope, not
a plan. Note what the backup does not contain: the workloads themselves,
their volumes, and any stack definitions that live in Git. Recovery is
therefore two exercises, restoring Portainer and redeploying stacks, and
both should be rehearsed.

Upgrades are normally a container image replacement against the same data
volume, but read the release notes for database migrations and agent
compatibility, pin the exact version you move to, and keep the previous
image available until the new server has managed every environment
successfully. Agent version skew across hosts is a common cause of one
environment misbehaving after an otherwise clean upgrade.

## Failure modes and security posture

Expect these failures: an environment showing as down because the agent
container was pruned by an over-eager cleanup, stacks failing to deploy
because a referenced network or volume was renamed, TLS certificate expiry
on the Portainer UI itself locking everyone out of the management plane, and
disk exhaustion from image accumulation on managed hosts, which Portainer
will show you but not fix. Keep the UI behind TLS with a real certificate,
restrict who can reach it at the network layer as well as with accounts, and
remember the core fact of the product: Portainer access to a Docker
environment is host-administrator access wearing a friendly interface.
Grant it, log it, and review it accordingly.
