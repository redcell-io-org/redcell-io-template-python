# redcell-io-template-python

A GitHub template repository for a Python HTTP service on the redcell-io
delivery platform. It is a complete, working service on its own: a tiny
app, tests, a pinned Dockerfile, and the CI workflow that builds, signs
and promotes it. Creating a new service repository from this template
needs no manual edits to any file.

## Creating a service from this template

**Preferred:** ask the platform team to run its onboarding command
(`redcell onboard <service>`). It creates the repository from this
template, turns on the repository's security settings, and reports what
still needs a human step.

**Manual path:** on this repository's page, click **Use this template**,
and name the new repository `redcell-io-<service>` (for example
`redcell-io-orders`). No other naming is required.

## The derived-name rule

Nothing in this template names the service. At run time, the shared
workflows derive:
- the container image name, from the repository itself: `ghcr.io/<owner>/<repo>`
- the service name, from the repository name with the `redcell-io-`
  prefix removed (for example `redcell-io-orders` becomes `orders`)

This is why there is no placeholder anywhere in this template, and why
nothing needs filling in after creating a repository from it.

## The contract this service meets

- Listens on port `8080`.
- Runs as a non-root user in its container.
- Serves `GET /healthz`, returning `{"status": "ok"}`.
- Serves `GET /version`, returning `{"version": "<APP_VERSION>"}`
  (`"dev"` if the `APP_VERSION` environment variable isn't set).

## What happens after creation

Every push to `main` runs tests, then builds and signs a container
image, then opens a pull request in the platform's gitops repository.

**The first run on `main` may fail once, at the promote step.** Creating
a repository from this template starts a pipeline run straight away, and
the promote step needs a `GITOPS_TOKEN` secret that a new repository
doesn't have yet. Tests and the image build pass. Once the token is
available, re-run the failed job (or push again): it opens the onboarding
pull request automatically, with no manual gitops edit.

This repository's own CI only runs lint and tests (Python 3.14 and 3.15); the build and promote
jobs are switched off here so the template itself never builds or
publishes an image.
